import re
import time
import random
import logging
from typing import Optional, Dict, List
from urllib.parse import urlparse
import requests
from bs4 import BeautifulSoup
from config import USER_AGENTS, REQUEST_DELAY

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scraper.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def validate_email(email: str) -> bool:
    if not email or email == 'N/A':
        return False
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        return False
    
    invalid_patterns = [
        r'example\.com',
        r'test\.com',
        r'sample\.com',
        r'domain\.com',
        r'yourcompany\.com',
        r'email\.com$',
        r'^info@$',
        r'^contact@$',
        r'^admin@$'
    ]
    
    for pattern in invalid_patterns:
        if re.search(pattern, email, re.IGNORECASE):
            return False
    
    return True


def validate_phone(phone: str) -> bool:
    if not phone or phone == 'N/A':
        return False
    digits = re.sub(r'\D', '', phone)
    return len(digits) >= 10


def validate_linkedin_url(url: str) -> bool:
    if not url or url == 'N/A':
        return False
    linkedin_pattern = r'(https?://)?(www\.)?linkedin\.com/(in|company)/[\w\-]+'
    return bool(re.match(linkedin_pattern, url))


def normalize_phone(phone: str) -> str:
    if not phone:
        return 'N/A'
    digits = re.sub(r'\D', '', phone)
    if len(digits) == 10:
        return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
    elif len(digits) == 11 and digits[0] == '1':
        return f"+1 ({digits[1:4]}) {digits[4:7]}-{digits[7:]}"
    return phone


def normalize_linkedin_url(url: str) -> str:
    if not url or url == 'N/A':
        return 'N/A'
    url = url.strip()
    if not url.startswith('http'):
        url = 'https://' + url
    return url


def extract_emails_from_text(text: str) -> List[str]:
    if not text:
        return []
    email_pattern = r'\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b'
    emails = re.findall(email_pattern, text)
    return [email for email in emails if validate_email(email)]


def extract_phones_from_text(text: str) -> List[str]:
    if not text:
        return []
    phone_patterns = [
        r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',
        r'\(\d{3}\)\s*\d{3}[-.]?\d{4}',
        r'\b1[-.]?\d{3}[-.]?\d{3}[-.]?\d{4}\b'
    ]
    
    phones = []
    for pattern in phone_patterns:
        matches = re.findall(pattern, text)
        phones.extend(matches)
    
    return [normalize_phone(phone) for phone in phones if validate_phone(phone)]


def get_random_user_agent() -> str:
    return random.choice(USER_AGENTS)


def make_request(url: str, timeout: int = 15, retries: int = 3) -> Optional[requests.Response]:
    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'DNT': '1',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1'
    }
    
    for attempt in range(retries):
        try:
            time.sleep(REQUEST_DELAY + random.uniform(0, 1))
            response = requests.get(url, headers=headers, timeout=timeout)
            response.raise_for_status()
            return response
        except requests.RequestException as e:
            logger.warning(f"Request failed (attempt {attempt + 1}/{retries}): {str(e)}")
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
            else:
                logger.error(f"Failed to fetch {url} after {retries} attempts")
                return None
    
    return None


def extract_domain_from_url(url: str) -> str:
    try:
        parsed = urlparse(url)
        domain = parsed.netloc or parsed.path
        return domain.replace('www.', '')
    except:
        return ''


def clean_text(text: str) -> str:
    if not text:
        return 'N/A'
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    return text if text else 'N/A'


def deduplicate_leads(leads: List[Dict]) -> List[Dict]:
    seen = set()
    unique_leads = []
    
    for lead in leads:
        identifier = (
            lead.get('email', '').lower(),
            lead.get('linkedin_profile_link', '').lower(),
            lead.get('name', '').lower()
        )
        
        if identifier not in seen and any(identifier):
            seen.add(identifier)
            unique_leads.append(lead)
    
    logger.info(f"Deduplicated {len(leads)} leads to {len(unique_leads)} unique leads")
    return unique_leads


def scrape_website_for_contacts(url: str) -> Dict[str, str]:
    result = {
        'email': 'N/A',
        'phone': 'N/A',
        'linkedin': 'N/A'
    }
    
    response = make_request(url)
    if not response:
        return result
    
    try:
        soup = BeautifulSoup(response.content, 'html.parser')
        text = soup.get_text()
        
        emails = extract_emails_from_text(text)
        if emails:
            result['email'] = emails[0]
        
        phones = extract_phones_from_text(text)
        if phones:
            result['phone'] = phones[0]
        
        linkedin_links = soup.find_all('a', href=re.compile(r'linkedin\.com'))
        for link in linkedin_links:
            href = link.get('href', '')
            if validate_linkedin_url(href):
                result['linkedin'] = normalize_linkedin_url(href)
                break
        
        return result
    except Exception as e:
        logger.error(f"Error scraping {url}: {str(e)}")
        return result

import time
import random
import logging
from typing import List, Dict
from urllib.parse import quote_plus
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import utils
from config import SEARCH_KEYWORDS, US_MAJOR_CITIES, API_KEY

logger = logging.getLogger(__name__)


class BaseScraper:
    def __init__(self):
        self.leads = []
    
    def get_driver(self):
        chrome_options = Options()
        chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_argument(f'user-agent={utils.get_random_user_agent()}')
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        return driver


class YellowPagesScraper(BaseScraper):
    def __init__(self):
        super().__init__()
        self.base_url = "https://www.yellowpages.com"
    
    def scrape(self, keyword: str, location: str, max_pages: int = 3) -> List[Dict]:
        logger.info(f"Scraping YellowPages for '{keyword}' in {location}")
        leads = []
        
        try:
            for page in range(1, max_pages + 1):
                search_url = f"{self.base_url}/search?search_terms={quote_plus(keyword)}&geo_location_terms={quote_plus(location)}&page={page}"
                response = utils.make_request(search_url)
                
                if not response:
                    break
                
                soup = BeautifulSoup(response.content, 'html.parser')
                listings = soup.find_all('div', class_='result')
                
                if not listings:
                    break
                
                for listing in listings:
                    try:
                        lead = self._parse_listing(listing)
                        if lead and lead['name'] != 'N/A':
                            leads.append(lead)
                    except Exception as e:
                        logger.error(f"Error parsing listing: {str(e)}")
                        continue
                
                logger.info(f"Scraped page {page}, found {len(listings)} listings")
        
        except Exception as e:
            logger.error(f"Error scraping YellowPages: {str(e)}")
        
        return leads
    
    def _parse_listing(self, listing) -> Dict:
        lead = {
            'name': 'N/A',
            'email': 'N/A',
            'phone': 'N/A',
            'location': 'N/A',
            'linkedin_profile_link': 'N/A'
        }
        
        name_elem = listing.find('a', class_='business-name')
        if name_elem:
            lead['name'] = utils.clean_text(name_elem.get_text())
        
        phone_elem = listing.find('div', class_='phones')
        if phone_elem:
            phone_text = phone_elem.get_text()
            phones = utils.extract_phones_from_text(phone_text)
            if phones:
                lead['phone'] = phones[0]
        
        address_elem = listing.find('div', class_='street-address')
        locality_elem = listing.find('div', class_='locality')
        if address_elem and locality_elem:
            lead['location'] = utils.clean_text(locality_elem.get_text())
        
        website_elem = listing.find('a', class_='track-visit-website')
        if website_elem:
            website_url = website_elem.get('href')
            if website_url:
                contact_info = utils.scrape_website_for_contacts(website_url)
                if contact_info['email'] != 'N/A':
                    lead['email'] = contact_info['email']
                if contact_info['linkedin'] != 'N/A':
                    lead['linkedin_profile_link'] = contact_info['linkedin']
        
        return lead


class BingSearchScraper(BaseScraper):
    def __init__(self):
        super().__init__()
        self.base_url = "https://www.bing.com"
    
    def scrape(self, keyword: str, location: str, max_results: int = 20) -> List[Dict]:
        logger.info(f"Scraping Bing for '{keyword}' in {location}")
        leads = []
        
        try:
            driver = self.get_driver()
            search_query = f"{keyword} {location} contact email"
            search_url = f"{self.base_url}/search?q={quote_plus(search_query)}"
            
            driver.get(search_url)
            time.sleep(3)
            
            results = driver.find_elements(By.CSS_SELECTOR, 'li.b_algo')
            
            for result in results[:max_results]:
                try:
                    link_elem = result.find_element(By.TAG_NAME, 'a')
                    url = link_elem.get_attribute('href')
                    title = link_elem.text
                    
                    if url and 'linkedin.com' in url:
                        lead = {
                            'name': utils.clean_text(title),
                            'email': 'N/A',
                            'phone': 'N/A',
                            'location': location,
                            'linkedin_profile_link': utils.normalize_linkedin_url(url)
                        }
                        leads.append(lead)
                    elif url and not any(domain in url for domain in ['facebook.com', 'instagram.com', 'twitter.com']):
                        contact_info = utils.scrape_website_for_contacts(url)
                        if contact_info['email'] != 'N/A' or contact_info['phone'] != 'N/A':
                            lead = {
                                'name': utils.clean_text(title),
                                'email': contact_info['email'],
                                'phone': contact_info['phone'],
                                'location': location,
                                'linkedin_profile_link': contact_info['linkedin']
                            }
                            leads.append(lead)
                
                except Exception as e:
                    logger.error(f"Error parsing search result: {str(e)}")
                    continue
            
            driver.quit()
        
        except Exception as e:
            logger.error(f"Error scraping Bing: {str(e)}")
        
        return leads


class LinkedInProfileScraper(BaseScraper):
    def __init__(self):
        super().__init__()
        self.base_url = "https://www.bing.com"
    
    def scrape(self, keyword: str, location: str, max_results: int = 15) -> List[Dict]:
        logger.info(f"Searching for LinkedIn profiles: '{keyword}' in {location}")
        leads = []
        
        try:
            search_query = f"site:linkedin.com/in OR site:linkedin.com/company {keyword} {location}"
            search_url = f"{self.base_url}/search?q={quote_plus(search_query)}"
            
            response = utils.make_request(search_url)
            if not response:
                return leads
            
            soup = BeautifulSoup(response.content, 'html.parser')
            results = soup.find_all('li', class_='b_algo')
            
            for result in results[:max_results]:
                try:
                    link = result.find('a')
                    if not link:
                        continue
                    
                    url = link.get('href', '')
                    title = link.get_text()
                    
                    if 'linkedin.com' in url and utils.validate_linkedin_url(url):
                        name = utils.clean_text(title.split('|')[0].split('-')[0])
                        
                        lead = {
                            'name': name,
                            'email': 'N/A',
                            'phone': 'N/A',
                            'location': location,
                            'linkedin_profile_link': utils.normalize_linkedin_url(url)
                        }
                        leads.append(lead)
                
                except Exception as e:
                    logger.error(f"Error parsing LinkedIn result: {str(e)}")
                    continue
        
        except Exception as e:
            logger.error(f"Error scraping LinkedIn profiles: {str(e)}")
        
        return leads


class EventPlannerDirectoryScraper(BaseScraper):
    def __init__(self):
        super().__init__()
    
    def scrape_eventective(self, location: str, max_pages: int = 3) -> List[Dict]:
        logger.info(f"Scraping Eventective for planners in {location}")
        leads = []
        
        try:
            base_url = f"https://www.eventective.com/usa/{location.lower().replace(' ', '-')}/event-planners/"
            
            for page in range(1, max_pages + 1):
                url = f"{base_url}?page={page}" if page > 1 else base_url
                response = utils.make_request(url)
                
                if not response:
                    break
                
                soup = BeautifulSoup(response.content, 'html.parser')
                listings = soup.find_all('div', class_='vendor-item')
                
                if not listings:
                    break
                
                for listing in listings:
                    try:
                        lead = {
                            'name': 'N/A',
                            'email': 'N/A',
                            'phone': 'N/A',
                            'location': location,
                            'linkedin_profile_link': 'N/A'
                        }
                        
                        name_elem = listing.find('h3') or listing.find('h2')
                        if name_elem:
                            lead['name'] = utils.clean_text(name_elem.get_text())
                        
                        text = listing.get_text()
                        emails = utils.extract_emails_from_text(text)
                        if emails:
                            lead['email'] = emails[0]
                        
                        phones = utils.extract_phones_from_text(text)
                        if phones:
                            lead['phone'] = phones[0]
                        
                        if lead['name'] != 'N/A':
                            leads.append(lead)
                    
                    except Exception as e:
                        logger.error(f"Error parsing Eventective listing: {str(e)}")
                        continue
        
        except Exception as e:
            logger.error(f"Error scraping Eventective: {str(e)}")
        
        return leads


def run_all_scrapers(keyword: str, location: str) -> List[Dict]:
    all_leads = []
    
    yp_scraper = YellowPagesScraper()
    yp_leads = yp_scraper.scrape(keyword, location, max_pages=2)
    all_leads.extend(yp_leads)
    logger.info(f"YellowPages found {len(yp_leads)} leads")
    
    bing_scraper = BingSearchScraper()
    bing_leads = bing_scraper.scrape(keyword, location, max_results=15)
    all_leads.extend(bing_leads)
    logger.info(f"Bing found {len(bing_leads)} leads")
    
    linkedin_scraper = LinkedInProfileScraper()
    linkedin_leads = linkedin_scraper.scrape(keyword, location, max_results=10)
    all_leads.extend(linkedin_leads)
    logger.info(f"LinkedIn search found {len(linkedin_leads)} leads")
    
    directory_scraper = EventPlannerDirectoryScraper()
    directory_leads = directory_scraper.scrape_eventective(location, max_pages=2)
    all_leads.extend(directory_leads)
    logger.info(f"Directory search found {len(directory_leads)} leads")
    
    return all_leads

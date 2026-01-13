"""
Utility functions for hotel data extraction and processing
"""
import re
import logging
from typing import Optional, Dict, List
from bs4 import BeautifulSoup, Tag
import hotel_config

logger = logging.getLogger(__name__)


def extract_hotel_name(soup: BeautifulSoup) -> str:
    """Extract hotel name from page"""
    for selector in hotel_config.COMMON_SELECTORS['hotel_name']:
        element = soup.select_one(selector)
        if element:
            if element.name == 'meta':
                name = element.get('content', '')
            else:
                name = element.get_text(strip=True)
            if name:
                logger.debug(f"Found hotel name: {name}")
                return clean_hotel_text(name)
    
    # Fallback to title tag
    title = soup.find('title')
    if title:
        name = title.get_text(strip=True)
        # Clean up common title patterns
        name = re.sub(r'\s*\|.*$', '', name)
        name = re.sub(r'\s*-.*$', '', name)
        return clean_hotel_text(name)
    
    return 'N/A'


def extract_address(soup: BeautifulSoup) -> Dict[str, str]:
    """Extract address components from page"""
    address_data = {
        'address': 'N/A',
        'city': 'N/A',
        'state': 'N/A',
        'zip_code': 'N/A'
    }
    
    # Try structured data first
    for selector in hotel_config.COMMON_SELECTORS['address']:
        element = soup.select_one(selector)
        if element:
            address_text = element.get_text(strip=True)
            if address_text:
                parsed = parse_address(address_text)
                address_data.update(parsed)
                return address_data
    
    # Try to find address in text
    text = soup.get_text()
    lines = text.split('\n')
    for line in lines:
        if re.search(r'\d{5}(-\d{4})?', line):  # Has zip code
            parsed = parse_address(line)
            if parsed['city'] != 'N/A':
                address_data.update(parsed)
                return address_data
    
    return address_data


def parse_address(address_text: str) -> Dict[str, str]:
    """Parse address string into components"""
    result = {
        'address': 'N/A',
        'city': 'N/A',
        'state': 'N/A',
        'zip_code': 'N/A'
    }
    
    if not address_text:
        return result
    
    # Clean up the address text
    address_text = clean_hotel_text(address_text)
    
    # Extract zip code
    zip_match = re.search(r'\b(\d{5}(?:-\d{4})?)\b', address_text)
    if zip_match:
        result['zip_code'] = zip_match.group(1)
    
    # Extract state (2 letter code)
    state_match = re.search(r'\b([A-Z]{2})\b', address_text)
    if state_match:
        result['state'] = state_match.group(1)
    
    # Try to extract city (word(s) before state)
    if result['state'] != 'N/A':
        city_pattern = r'([A-Z][a-zA-Z\s]+?)\s*,?\s*' + re.escape(result['state'])
        city_match = re.search(city_pattern, address_text)
        if city_match:
            result['city'] = city_match.group(1).strip()
    
    # The rest is the street address
    result['address'] = address_text
    
    return result


def extract_phone(soup: BeautifulSoup) -> str:
    """Extract phone number from page"""
    # Try phone links first
    phone_links = soup.find_all('a', href=re.compile(r'tel:'))
    if phone_links:
        phone = phone_links[0].get('href', '').replace('tel:', '')
        if phone:
            return normalize_phone(phone)
    
    # Try selectors
    for selector in hotel_config.COMMON_SELECTORS['phone']:
        element = soup.select_one(selector)
        if element:
            phone = element.get_text(strip=True)
            if phone and validate_phone(phone):
                return normalize_phone(phone)
    
    # Search in page text
    text = soup.get_text()
    phones = extract_phones_from_text(text)
    if phones:
        return phones[0]
    
    return 'N/A'


def extract_email(soup: BeautifulSoup) -> str:
    """Extract email from page"""
    # Try email links first
    email_links = soup.find_all('a', href=re.compile(r'mailto:'))
    if email_links:
        email = email_links[0].get('href', '').replace('mailto:', '')
        if validate_email(email):
            return email.lower()
    
    # Try selectors
    for selector in hotel_config.COMMON_SELECTORS['email']:
        element = soup.select_one(selector)
        if element:
            email = element.get_text(strip=True)
            if validate_email(email):
                return email.lower()
    
    # Search in page text
    text = soup.get_text()
    emails = extract_emails_from_text(text)
    if emails:
        return emails[0]
    
    return 'N/A'


def extract_amenities(soup: BeautifulSoup) -> str:
    """Extract amenities list from page"""
    amenities_list = []
    
    for selector in hotel_config.COMMON_SELECTORS['amenities']:
        elements = soup.select(selector)
        for element in elements:
            amenity = element.get_text(strip=True)
            if amenity and len(amenity) < 100:  # Reasonable amenity length
                amenities_list.append(amenity)
    
    # Look for common amenity keywords in lists
    lists = soup.find_all(['ul', 'ol'])
    for lst in lists:
        list_text = lst.get_text().lower()
        if any(keyword in list_text for keyword in ['amenity', 'amenities', 'feature', 'facility']):
            items = lst.find_all('li')
            for item in items:
                amenity = item.get_text(strip=True)
                if amenity and len(amenity) < 100:
                    amenities_list.append(amenity)
    
    if amenities_list:
        # Remove duplicates while preserving order
        seen = set()
        unique_amenities = []
        for amenity in amenities_list:
            amenity_lower = amenity.lower()
            if amenity_lower not in seen:
                seen.add(amenity_lower)
                unique_amenities.append(amenity)
        return '; '.join(unique_amenities[:20])  # Limit to 20 amenities
    
    return 'N/A'


def extract_description(soup: BeautifulSoup) -> str:
    """Extract hotel description from page"""
    for selector in hotel_config.COMMON_SELECTORS['description']:
        element = soup.select_one(selector)
        if element:
            if element.name == 'meta':
                desc = element.get('content', '')
            else:
                desc = element.get_text(strip=True)
            if desc and len(desc) > 50:  # Reasonable description length
                return clean_hotel_text(desc)[:500]  # Limit length
    
    return 'N/A'


def extract_meeting_rooms(soup: BeautifulSoup, hotel_url: str, hotel_name: str) -> List[Dict]:
    """Extract meeting room data from page"""
    meeting_rooms = []
    
    # Look for meeting room sections
    for selector in hotel_config.COMMON_SELECTORS['meeting_rooms']:
        elements = soup.select(selector)
        for element in elements:
            room_data = parse_meeting_room_element(element, hotel_url, hotel_name)
            if room_data:
                meeting_rooms.append(room_data)
    
    # Look for tables with meeting room data
    tables = soup.find_all('table')
    for table in tables:
        table_text = table.get_text().lower()
        if any(keyword in table_text for keyword in hotel_config.MEETING_ROOM_KEYWORDS):
            rooms = parse_meeting_room_table(table, hotel_url, hotel_name)
            meeting_rooms.extend(rooms)
    
    return meeting_rooms


def parse_meeting_room_element(element: Tag, hotel_url: str, hotel_name: str) -> Optional[Dict]:
    """Parse a single meeting room element"""
    room_data = {
        'hotel_url': hotel_url,
        'hotel_name': hotel_name,
        'room_name': 'N/A',
        'room_type': 'N/A',
        'capacity_theater': 'N/A',
        'capacity_classroom': 'N/A',
        'capacity_banquet': 'N/A',
        'capacity_reception': 'N/A',
        'capacity_u_shape': 'N/A',
        'capacity_boardroom': 'N/A',
        'square_feet': 'N/A',
        'dimensions': 'N/A',
        'ceiling_height': 'N/A',
        'av_equipment': 'N/A',
        'wifi': 'N/A',
        'natural_light': 'N/A',
        'divisible': 'N/A',
        'catering_available': 'N/A',
        'amenities': 'N/A',
        'notes': 'N/A'
    }
    
    text = element.get_text()
    
    # Extract room name
    heading = element.find(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
    if heading:
        room_data['room_name'] = clean_hotel_text(heading.get_text(strip=True))
    
    # Extract capacities
    numbers = re.findall(r'\d+', text)
    if numbers:
        # Try to match capacity keywords
        for capacity_type, keywords in hotel_config.CAPACITY_KEYWORDS.items():
            for keyword in keywords:
                pattern = rf'{keyword}[:\s]+(\d+)'
                match = re.search(pattern, text, re.IGNORECASE)
                if match:
                    room_data[f'capacity_{capacity_type}'] = match.group(1)
    
    # Extract square footage
    sqft_match = re.search(r'(\d+[\d,]*)\s*(?:sq\.?\s*ft|square\s+feet)', text, re.IGNORECASE)
    if sqft_match:
        room_data['square_feet'] = sqft_match.group(1).replace(',', '')
    
    # Extract dimensions
    dim_match = re.search(r'(\d+[\d,]*)\s*[xX×]\s*(\d+[\d,]*)\s*(?:ft|feet)?', text)
    if dim_match:
        room_data['dimensions'] = f"{dim_match.group(1)} x {dim_match.group(2)}"
    
    # Check for features
    text_lower = text.lower()
    if 'wifi' in text_lower or 'wi-fi' in text_lower:
        room_data['wifi'] = 'Yes'
    if 'natural light' in text_lower or 'windows' in text_lower:
        room_data['natural_light'] = 'Yes'
    if 'divisible' in text_lower or 'dividable' in text_lower:
        room_data['divisible'] = 'Yes'
    
    # Only return if we found a room name or capacity
    if room_data['room_name'] != 'N/A' or any(
        room_data[f'capacity_{ct}'] != 'N/A' for ct in hotel_config.CAPACITY_KEYWORDS.keys()
    ):
        return room_data
    
    return None


def parse_meeting_room_table(table: Tag, hotel_url: str, hotel_name: str) -> List[Dict]:
    """Parse meeting room data from a table"""
    rooms = []
    
    # Get headers
    headers = []
    header_row = table.find('thead')
    if header_row:
        headers = [th.get_text(strip=True).lower() for th in header_row.find_all(['th', 'td'])]
    else:
        first_row = table.find('tr')
        if first_row:
            headers = [th.get_text(strip=True).lower() for th in first_row.find_all(['th', 'td'])]
    
    # Get data rows
    rows = table.find_all('tr')
    for row in rows[1:]:  # Skip header row
        cells = row.find_all(['td', 'th'])
        if len(cells) > 0:
            room_data = {
                'hotel_url': hotel_url,
                'hotel_name': hotel_name,
                'room_name': 'N/A',
                'room_type': 'N/A',
                'capacity_theater': 'N/A',
                'capacity_classroom': 'N/A',
                'capacity_banquet': 'N/A',
                'capacity_reception': 'N/A',
                'capacity_u_shape': 'N/A',
                'capacity_boardroom': 'N/A',
                'square_feet': 'N/A',
                'dimensions': 'N/A',
                'ceiling_height': 'N/A',
                'av_equipment': 'N/A',
                'wifi': 'N/A',
                'natural_light': 'N/A',
                'divisible': 'N/A',
                'catering_available': 'N/A',
                'amenities': 'N/A',
                'notes': 'N/A'
            }
            
            for idx, cell in enumerate(cells):
                cell_text = clean_hotel_text(cell.get_text(strip=True))
                if idx < len(headers):
                    header = headers[idx]
                    
                    # Map header to field
                    if 'name' in header or 'room' in header:
                        room_data['room_name'] = cell_text
                    elif 'theater' in header or 'theatre' in header:
                        room_data['capacity_theater'] = extract_number(cell_text)
                    elif 'classroom' in header or 'class' in header:
                        room_data['capacity_classroom'] = extract_number(cell_text)
                    elif 'banquet' in header or 'dinner' in header:
                        room_data['capacity_banquet'] = extract_number(cell_text)
                    elif 'reception' in header or 'standing' in header:
                        room_data['capacity_reception'] = extract_number(cell_text)
                    elif 'u-shape' in header or 'u shape' in header:
                        room_data['capacity_u_shape'] = extract_number(cell_text)
                    elif 'boardroom' in header or 'board' in header:
                        room_data['capacity_boardroom'] = extract_number(cell_text)
                    elif 'sq' in header or 'square' in header or 'area' in header:
                        room_data['square_feet'] = extract_number(cell_text)
                    elif 'dimension' in header or 'size' in header:
                        room_data['dimensions'] = cell_text
            
            if room_data['room_name'] != 'N/A':
                rooms.append(room_data)
    
    return rooms


def extract_guest_rooms(soup: BeautifulSoup, hotel_url: str, hotel_name: str) -> List[Dict]:
    """Extract guest room data from page"""
    guest_rooms = []
    
    # Look for room type sections
    for selector in hotel_config.COMMON_SELECTORS['guest_rooms']:
        elements = soup.select(selector)
        for element in elements:
            room_data = parse_guest_room_element(element, hotel_url, hotel_name)
            if room_data:
                guest_rooms.append(room_data)
    
    return guest_rooms


def parse_guest_room_element(element: Tag, hotel_url: str, hotel_name: str) -> Optional[Dict]:
    """Parse a single guest room element"""
    room_data = {
        'hotel_url': hotel_url,
        'hotel_name': hotel_name,
        'room_type': 'N/A',
        'room_name': 'N/A',
        'number_of_rooms': 'N/A',
        'square_feet': 'N/A',
        'bed_type': 'N/A',
        'bed_count': 'N/A',
        'max_occupancy': 'N/A',
        'view_type': 'N/A',
        'bathroom_type': 'N/A',
        'amenities': 'N/A',
        'description': 'N/A',
        'price_range': 'N/A'
    }
    
    text = element.get_text()
    text_lower = text.lower()
    
    # Extract room name/type
    heading = element.find(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
    if heading:
        name = clean_hotel_text(heading.get_text(strip=True))
        room_data['room_name'] = name
        
        # Identify room type from name
        for keyword in hotel_config.GUEST_ROOM_KEYWORDS:
            if keyword in name.lower():
                room_data['room_type'] = keyword.capitalize()
                break
    
    # Extract bed type
    bed_patterns = [
        (r'(\d+)\s+king', 'King'),
        (r'(\d+)\s+queen', 'Queen'),
        (r'(\d+)\s+double', 'Double'),
        (r'(\d+)\s+twin', 'Twin'),
        (r'king\s+bed', 'King'),
        (r'queen\s+bed', 'Queen'),
        (r'double\s+bed', 'Double'),
        (r'twin\s+bed', 'Twin')
    ]
    
    for pattern, bed_name in bed_patterns:
        match = re.search(pattern, text_lower)
        if match:
            room_data['bed_type'] = bed_name
            if match.groups():
                room_data['bed_count'] = match.group(1)
            else:
                room_data['bed_count'] = '1'
            break
    
    # Extract square footage
    sqft_match = re.search(r'(\d+[\d,]*)\s*(?:sq\.?\s*ft|square\s+feet)', text, re.IGNORECASE)
    if sqft_match:
        room_data['square_feet'] = sqft_match.group(1).replace(',', '')
    
    # Extract occupancy
    occ_match = re.search(r'(?:sleeps|accommodates|occupancy)[:\s]+(\d+)', text_lower)
    if occ_match:
        room_data['max_occupancy'] = occ_match.group(1)
    
    # Extract amenities from list
    amenities_list = []
    ul_elements = element.find_all(['ul', 'ol'])
    for ul in ul_elements:
        items = ul.find_all('li')
        for item in items:
            amenity = item.get_text(strip=True)
            if amenity and len(amenity) < 100:
                amenities_list.append(amenity)
    
    if amenities_list:
        room_data['amenities'] = '; '.join(amenities_list[:15])
    
    # Only return if we found a room name
    if room_data['room_name'] != 'N/A':
        return room_data
    
    return None


def validate_email(email: str) -> bool:
    """Validate email address"""
    if not email or email == 'N/A':
        return False
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_phone(phone: str) -> bool:
    """Validate phone number"""
    if not phone or phone == 'N/A':
        return False
    digits = re.sub(r'\D', '', phone)
    return len(digits) >= 10


def normalize_phone(phone: str) -> str:
    """Normalize phone number format"""
    if not phone:
        return 'N/A'
    digits = re.sub(r'\D', '', phone)
    if len(digits) == 10:
        return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
    elif len(digits) == 11 and digits[0] == '1':
        return f"+1 ({digits[1:4]}) {digits[4:7]}-{digits[7:]}"
    return phone


def extract_emails_from_text(text: str) -> List[str]:
    """Extract email addresses from text"""
    if not text:
        return []
    email_pattern = r'\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b'
    emails = re.findall(email_pattern, text)
    return [email.lower() for email in emails if validate_email(email)]


def extract_phones_from_text(text: str) -> List[str]:
    """Extract phone numbers from text"""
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


def clean_hotel_text(text: str) -> str:
    """Clean and normalize text"""
    if not text:
        return 'N/A'
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    # Remove special characters at start/end
    text = re.sub(r'^[^\w]+|[^\w]+$', '', text)
    return text if text else 'N/A'


def extract_number(text: str) -> str:
    """Extract first number from text"""
    if not text:
        return 'N/A'
    match = re.search(r'\d+[\d,]*', text)
    if match:
        return match.group(0).replace(',', '')
    return 'N/A'


def check_boolean_feature(soup: BeautifulSoup, keywords: List[str]) -> str:
    """Check if a feature is mentioned on the page"""
    text = soup.get_text().lower()
    for keyword in keywords:
        if keyword.lower() in text:
            return 'Yes'
    return 'No'


def extract_star_rating(soup: BeautifulSoup) -> str:
    """Extract hotel star rating"""
    # Look for star rating patterns
    text = soup.get_text()
    star_match = re.search(r'(\d+(?:\.\d+)?)\s*(?:star|★)', text, re.IGNORECASE)
    if star_match:
        return star_match.group(1)
    
    # Look for star elements
    star_elements = soup.find_all(class_=re.compile(r'star|rating'))
    for element in star_elements:
        star_text = element.get_text(strip=True)
        star_match = re.search(r'\d+(?:\.\d+)?', star_text)
        if star_match:
            return star_match.group(0)
    
    return 'N/A'

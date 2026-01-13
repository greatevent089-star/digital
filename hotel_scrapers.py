"""hotel_scrapers.py

Hotel profile scraping framework.

Scrapes hotel overview info, meeting room specs, and guest room details from a given hotel URL.

This module intentionally uses heuristic extraction so it can operate across many different hotel
websites and major booking platforms.
"""

import logging
import random
import time
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple
from urllib.parse import urlparse, urljoin

from bs4 import BeautifulSoup
from fake_useragent import UserAgent
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

import hotel_config
import hotel_utils

logger = logging.getLogger(__name__)


@dataclass
class HotelScrapeResult:
    overview: Dict
    meeting_rooms: List[Dict]
    guest_rooms: List[Dict]


def detect_platform(url: str) -> str:
    domain = urlparse(url).netloc.lower()
    if 'booking.com' in domain:
        return 'booking.com'
    if 'expedia.' in domain or 'hotels.com' in domain:
        return 'expedia'
    if 'tripadvisor.' in domain:
        return 'tripadvisor'
    if 'airbnb.' in domain:
        return 'airbnb'
    return 'generic'


class HotelScraper:
    def __init__(self, headless: bool = True):
        self.headless = headless
        self._ua = None

    def get_user_agent(self) -> str:
        if self._ua is None:
            try:
                self._ua = UserAgent()
            except Exception:
                self._ua = None

        if self._ua is not None:
            try:
                return self._ua.random
            except Exception:
                pass

        return random.choice(hotel_config.USER_AGENTS)

    def get_driver(self) -> webdriver.Chrome:
        chrome_options = Options()
        if self.headless:
            chrome_options.add_argument('--headless=new')

        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_argument(f'user-agent={self.get_user_agent()}')
        chrome_options.add_experimental_option('excludeSwitches', ['enable-automation'])
        chrome_options.add_experimental_option('useAutomationExtension', False)

        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.set_page_load_timeout(hotel_config.HOTEL_TIMEOUT)
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        return driver

    def polite_delay(self):
        delay = random.uniform(hotel_config.MIN_DELAY, hotel_config.MAX_DELAY)
        time.sleep(delay)

    def fetch_soup(self, driver: webdriver.Chrome, url: str) -> BeautifulSoup:
        last_exc: Optional[Exception] = None
        for attempt in range(hotel_config.HOTEL_MAX_RETRIES):
            try:
                logger.info(f"Fetching page (attempt {attempt + 1}/{hotel_config.HOTEL_MAX_RETRIES}): {url}")
                driver.get(url)
                WebDriverWait(driver, hotel_config.HOTEL_TIMEOUT).until(
                    lambda d: d.execute_script('return document.readyState') == 'complete'
                )

                # Small scroll to trigger lazy-loaded sections
                try:
                    driver.execute_script('window.scrollTo(0, document.body.scrollHeight * 0.25);')
                    time.sleep(1)
                    driver.execute_script('window.scrollTo(0, document.body.scrollHeight * 0.5);')
                    time.sleep(1)
                    driver.execute_script('window.scrollTo(0, 0);')
                except Exception:
                    pass

                html = driver.page_source
                return BeautifulSoup(html, 'lxml')
            except Exception as exc:
                last_exc = exc
                logger.warning(f"Error fetching {url}: {exc}")
                if attempt < hotel_config.HOTEL_MAX_RETRIES - 1:
                    time.sleep(2 ** attempt)

        raise last_exc if last_exc else RuntimeError('Unknown error fetching page')

    def find_related_pages(self, soup: BeautifulSoup, base_url: str) -> Tuple[List[str], List[str]]:
        meeting_urls: List[str] = []
        room_urls: List[str] = []

        anchors = soup.find_all('a', href=True)
        for a in anchors:
            href = a.get('href')
            text = (a.get_text() or '').strip().lower()
            if not href:
                continue

            url = urljoin(base_url, href)
            if urlparse(url).netloc and urlparse(url).netloc != urlparse(base_url).netloc:
                continue

            if any(k in text for k in ['meeting', 'meetings', 'events', 'event', 'conference', 'weddings']):
                meeting_urls.append(url)
            if any(k in text for k in ['rooms', 'suites', 'accommodations', 'stay']):
                room_urls.append(url)

        meeting_urls = list(dict.fromkeys(meeting_urls))[:3]
        room_urls = list(dict.fromkeys(room_urls))[:3]
        return meeting_urls, room_urls

    def scrape(self, url: str) -> HotelScrapeResult:
        driver = self.get_driver()
        try:
            soup = self.fetch_soup(driver, url)

            hotel_name = hotel_utils.extract_hotel_name(soup)
            address_data = hotel_utils.extract_address(soup)

            overview = {
                'url': url,
                'hotel_name': hotel_name,
                'address': address_data.get('address', 'N/A'),
                'city': address_data.get('city', 'N/A'),
                'state': address_data.get('state', 'N/A'),
                'zip_code': address_data.get('zip_code', 'N/A'),
                'phone': hotel_utils.extract_phone(soup),
                'email': hotel_utils.extract_email(soup),
                'website': urlparse(url).netloc,
                'star_rating': hotel_utils.extract_star_rating(soup),
                'total_rooms': 'N/A',
                'parking': hotel_utils.check_boolean_feature(soup, ['parking', 'valet']),
                'dining': hotel_utils.check_boolean_feature(soup, ['restaurant', 'dining', 'bar']),
                'fitness_center': hotel_utils.check_boolean_feature(soup, ['fitness', 'gym']),
                'pool': hotel_utils.check_boolean_feature(soup, ['pool']),
                'spa': hotel_utils.check_boolean_feature(soup, ['spa']),
                'business_center': hotel_utils.check_boolean_feature(soup, ['business center']),
                'wifi': hotel_utils.check_boolean_feature(soup, ['wifi', 'wi-fi']),
                'airport_shuttle': hotel_utils.check_boolean_feature(soup, ['airport shuttle', 'shuttle']),
                'pet_friendly': hotel_utils.check_boolean_feature(soup, ['pet friendly', 'pets allowed']),
                'accessibility': hotel_utils.check_boolean_feature(soup, ['accessible', 'accessibility', 'ada']),
                'check_in_time': 'N/A',
                'check_out_time': 'N/A',
                'cancellation_policy': 'N/A',
                'amenities': hotel_utils.extract_amenities(soup),
                'description': hotel_utils.extract_description(soup),
                'scrape_status': 'SUCCESS',
                'error_message': 'N/A',
            }

            meeting_rooms = hotel_utils.extract_meeting_rooms(soup, url, hotel_name)
            guest_rooms = hotel_utils.extract_guest_rooms(soup, url, hotel_name)

            meeting_pages, room_pages = self.find_related_pages(soup, url)

            for meeting_url in meeting_pages:
                self.polite_delay()
                try:
                    msoup = self.fetch_soup(driver, meeting_url)
                    meeting_rooms.extend(hotel_utils.extract_meeting_rooms(msoup, url, hotel_name))
                except Exception as exc:
                    logger.info(f"Failed to scrape meeting page {meeting_url}: {exc}")

            for room_url in room_pages:
                self.polite_delay()
                try:
                    rsoup = self.fetch_soup(driver, room_url)
                    guest_rooms.extend(hotel_utils.extract_guest_rooms(rsoup, url, hotel_name))
                except Exception as exc:
                    logger.info(f"Failed to scrape rooms page {room_url}: {exc}")

            meeting_rooms = self.deduplicate_records(meeting_rooms, ['hotel_url', 'room_name', 'dimensions', 'square_feet'])
            guest_rooms = self.deduplicate_records(guest_rooms, ['hotel_url', 'room_name', 'bed_type', 'square_feet'])

            return HotelScrapeResult(overview=overview, meeting_rooms=meeting_rooms, guest_rooms=guest_rooms)

        except Exception as exc:
            logger.error(f"Hotel scraping failed for {url}: {exc}", exc_info=True)
            overview = {
                'url': url,
                'hotel_name': 'N/A',
                'address': 'N/A',
                'city': 'N/A',
                'state': 'N/A',
                'zip_code': 'N/A',
                'phone': 'N/A',
                'email': 'N/A',
                'website': urlparse(url).netloc,
                'star_rating': 'N/A',
                'total_rooms': 'N/A',
                'parking': 'N/A',
                'dining': 'N/A',
                'fitness_center': 'N/A',
                'pool': 'N/A',
                'spa': 'N/A',
                'business_center': 'N/A',
                'wifi': 'N/A',
                'airport_shuttle': 'N/A',
                'pet_friendly': 'N/A',
                'accessibility': 'N/A',
                'check_in_time': 'N/A',
                'check_out_time': 'N/A',
                'cancellation_policy': 'N/A',
                'amenities': 'N/A',
                'description': 'N/A',
                'scrape_status': 'FAILED',
                'error_message': str(exc)[:300],
            }
            return HotelScrapeResult(overview=overview, meeting_rooms=[], guest_rooms=[])
        finally:
            try:
                driver.quit()
            except Exception:
                pass

    @staticmethod
    def deduplicate_records(records: List[Dict], key_fields: List[str]) -> List[Dict]:
        seen = set()
        unique = []
        for rec in records:
            key = tuple((rec.get(f) or '').strip().lower() for f in key_fields)
            if key in seen:
                continue
            if not any(key):
                continue
            seen.add(key)
            unique.append(rec)
        return unique


class GenericHotelScraper(HotelScraper):
    pass


class BookingComScraper(HotelScraper):
    """Booking.com pages are heavily dynamic. This scraper still uses the base heuristic extraction."""

    def scrape(self, url: str) -> HotelScrapeResult:
        if 'booking.com' in url and 'lang=' not in url:
            sep = '&' if '?' in url else '?'
            url = f"{url}{sep}lang=en-us"
        return super().scrape(url)


class ExpediaScraper(HotelScraper):
    """Expedia/Hotels.com style pages. Uses the base heuristic extraction."""

    pass


class TripAdvisorScraper(HotelScraper):
    """TripAdvisor pages. Uses the base heuristic extraction."""

    pass


def get_scraper_for_url(url: str, headless: bool = True) -> HotelScraper:
    platform = detect_platform(url)

    if platform == 'booking.com':
        return BookingComScraper(headless=headless)
    if platform == 'expedia':
        return ExpediaScraper(headless=headless)
    if platform == 'tripadvisor':
        return TripAdvisorScraper(headless=headless)

    return GenericHotelScraper(headless=headless)

import logging
import pandas as pd
from scrapers import run_all_scrapers
from utils import deduplicate_leads
from main import clean_and_validate_leads, save_to_csv

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scraper.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def run_custom_search(keywords, locations, output_filename='custom_leads.csv'):
    print("\n" + "="*60)
    print("CUSTOM LEAD GENERATION")
    print("="*60)
    print(f"Keywords: {keywords}")
    print(f"Locations: {locations}")
    print(f"Output: {output_filename}")
    print("="*60 + "\n")
    
    all_leads = []
    total = len(keywords) * len(locations)
    current = 0
    
    for location in locations:
        for keyword in keywords:
            current += 1
            print(f"\nSearching: '{keyword}' in {location} ({current}/{total})")
            
            try:
                leads = run_all_scrapers(keyword, location)
                all_leads.extend(leads)
                logger.info(f"Collected {len(leads)} leads from {location}")
            except Exception as e:
                logger.error(f"Error processing {keyword} in {location}: {str(e)}")
                continue
    
    logger.info(f"Total raw leads collected: {len(all_leads)}")
    
    cleaned_leads = clean_and_validate_leads(all_leads)
    
    if cleaned_leads:
        save_to_csv(cleaned_leads, output_filename)
        return cleaned_leads
    else:
        logger.warning("No valid leads found")
        return []


if __name__ == "__main__":
    keywords = [
        'event planner',
        'wedding planner'
    ]
    
    locations = [
        'New York NY',
        'Los Angeles CA',
        'Chicago IL'
    ]
    
    leads = run_custom_search(keywords, locations, 'custom_event_planners.csv')
    
    print(f"\n✓ Custom search complete! Found {len(leads)} leads.\n")

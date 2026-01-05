import logging
import pandas as pd
import time
from typing import List, Dict
from config import (
    SEARCH_KEYWORDS,
    US_MAJOR_CITIES,
    OUTPUT_FILE,
    OUTPUT_FIELDS
)
from scrapers import run_all_scrapers
from utils import deduplicate_leads, validate_email, validate_phone

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scraper.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def validate_lead(lead: Dict) -> bool:
    if lead.get('name') == 'N/A':
        return False
    
    has_contact = (
        validate_email(lead.get('email', 'N/A')) or
        validate_phone(lead.get('phone', 'N/A')) or
        lead.get('linkedin_profile_link', 'N/A') != 'N/A'
    )
    
    return has_contact


def clean_and_validate_leads(leads: List[Dict]) -> List[Dict]:
    logger.info(f"Cleaning and validating {len(leads)} leads")
    
    valid_leads = [lead for lead in leads if validate_lead(lead)]
    logger.info(f"Found {len(valid_leads)} valid leads with contact information")
    
    unique_leads = deduplicate_leads(valid_leads)
    
    return unique_leads


def save_to_csv(leads: List[Dict], filename: str):
    if not leads:
        logger.warning("No leads to save")
        return
    
    df = pd.DataFrame(leads, columns=OUTPUT_FIELDS)
    
    df = df.fillna('N/A')
    
    for col in OUTPUT_FIELDS:
        if col not in df.columns:
            df[col] = 'N/A'
    
    df = df[OUTPUT_FIELDS]
    
    df.to_csv(filename, index=False, encoding='utf-8')
    logger.info(f"Saved {len(df)} leads to {filename}")
    
    stats = {
        'total_leads': len(df),
        'with_email': len(df[df['email'] != 'N/A']),
        'with_phone': len(df[df['phone'] != 'N/A']),
        'with_linkedin': len(df[df['linkedin_profile_link'] != 'N/A'])
    }
    
    logger.info(f"Statistics: {stats}")
    print("\n" + "="*60)
    print(f"LEAD GENERATION COMPLETE")
    print("="*60)
    print(f"Total Leads: {stats['total_leads']}")
    print(f"Leads with Email: {stats['with_email']}")
    print(f"Leads with Phone: {stats['with_phone']}")
    print(f"Leads with LinkedIn: {stats['with_linkedin']}")
    print(f"Output File: {filename}")
    print("="*60 + "\n")


def main():
    logger.info("Starting Event Planner Lead Generation")
    print("\n" + "="*60)
    print("EVENT PLANNER LEAD GENERATION SYSTEM")
    print("="*60 + "\n")
    
    all_leads = []
    
    selected_cities = US_MAJOR_CITIES[:10]
    selected_keywords = SEARCH_KEYWORDS[:3]
    
    total_combinations = len(selected_cities) * len(selected_keywords)
    current = 0
    
    for city in selected_cities:
        for keyword in selected_keywords:
            current += 1
            logger.info(f"Processing {current}/{total_combinations}: '{keyword}' in {city}")
            print(f"\nSearching: '{keyword}' in {city} ({current}/{total_combinations})")
            
            try:
                leads = run_all_scrapers(keyword, city)
                all_leads.extend(leads)
                logger.info(f"Collected {len(leads)} leads from {city}")
                
                time.sleep(2)
            
            except Exception as e:
                logger.error(f"Error processing {keyword} in {city}: {str(e)}")
                continue
    
    logger.info(f"Total raw leads collected: {len(all_leads)}")
    
    cleaned_leads = clean_and_validate_leads(all_leads)
    
    if cleaned_leads:
        save_to_csv(cleaned_leads, OUTPUT_FILE)
        logger.info("Lead generation completed successfully")
    else:
        logger.warning("No valid leads found")
        print("\nNo valid leads were found. Please check the logs for details.")
    
    return cleaned_leads


if __name__ == "__main__":
    try:
        leads = main()
    except KeyboardInterrupt:
        logger.info("Script interrupted by user")
        print("\nScript interrupted. Partial results may be available in the log file.")
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}", exc_info=True)
        print(f"\nAn error occurred: {str(e)}")
        print("Please check scraper.log for details.")

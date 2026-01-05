import logging
from scrapers import run_all_scrapers
from utils import deduplicate_leads
import pandas as pd

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def quick_test():
    print("\n" + "="*60)
    print("QUICK TEST - Event Planner Lead Scraper")
    print("="*60 + "\n")
    
    test_keyword = "event planner"
    test_location = "New York NY"
    
    print(f"Testing with: '{test_keyword}' in {test_location}\n")
    print("This will take a few minutes...\n")
    
    try:
        leads = run_all_scrapers(test_keyword, test_location)
        
        print(f"\nRaw leads collected: {len(leads)}")
        
        unique_leads = deduplicate_leads(leads)
        print(f"Unique leads after deduplication: {len(unique_leads)}")
        
        if unique_leads:
            df = pd.DataFrame(unique_leads)
            
            print("\n" + "="*60)
            print("SAMPLE RESULTS (First 5 leads):")
            print("="*60)
            print(df.head().to_string())
            
            stats = {
                'total': len(df),
                'with_email': len(df[df['email'] != 'N/A']),
                'with_phone': len(df[df['phone'] != 'N/A']),
                'with_linkedin': len(df[df['linkedin_profile_link'] != 'N/A'])
            }
            
            print("\n" + "="*60)
            print("STATISTICS:")
            print("="*60)
            print(f"Total Leads: {stats['total']}")
            print(f"With Email: {stats['with_email']}")
            print(f"With Phone: {stats['with_phone']}")
            print(f"With LinkedIn: {stats['with_linkedin']}")
            print("="*60 + "\n")
            
            df.to_csv('quick_test_results.csv', index=False)
            print("Results saved to: quick_test_results.csv\n")
        else:
            print("\nNo leads found. This could be due to:")
            print("- Network connectivity issues")
            print("- Website structure changes")
            print("- Rate limiting by websites")
            print("\nCheck scraper.log for details.\n")
    
    except Exception as e:
        logger.error(f"Test failed: {str(e)}", exc_info=True)
        print(f"\nTest failed with error: {str(e)}")
        print("Check scraper.log for details.\n")


if __name__ == "__main__":
    quick_test()

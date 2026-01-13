"""
Test script for hotel scraping functionality
"""
import logging
import sys
from hotel_scrapers import get_scraper_for_url

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def test_scraper(url: str, headless: bool = True):
    """Test scraper on a single URL"""
    print("\n" + "="*70)
    print("HOTEL SCRAPER TEST")
    print("="*70)
    print(f"Testing URL: {url}")
    print(f"Headless mode: {headless}")
    print("="*70 + "\n")
    
    try:
        scraper = get_scraper_for_url(url, headless=headless)
        result = scraper.scrape(url)
        
        # Display overview
        print("\n--- HOTEL OVERVIEW ---")
        overview = result.overview
        for key, value in overview.items():
            if key not in ['description', 'amenities', 'error_message']:
                print(f"{key}: {value}")
        
        if overview.get('description') != 'N/A':
            print(f"\nDescription: {overview['description'][:200]}...")
        
        if overview.get('amenities') != 'N/A':
            print(f"\nAmenities: {overview['amenities'][:200]}...")
        
        # Display meeting rooms
        print(f"\n--- MEETING ROOMS ({len(result.meeting_rooms)}) ---")
        for idx, room in enumerate(result.meeting_rooms[:5], 1):
            print(f"\n{idx}. {room.get('room_name', 'N/A')}")
            print(f"   Square feet: {room.get('square_feet', 'N/A')}")
            print(f"   Theater capacity: {room.get('capacity_theater', 'N/A')}")
            print(f"   Banquet capacity: {room.get('capacity_banquet', 'N/A')}")
            print(f"   Dimensions: {room.get('dimensions', 'N/A')}")
        
        if len(result.meeting_rooms) > 5:
            print(f"\n   ... and {len(result.meeting_rooms) - 5} more meeting rooms")
        
        # Display guest rooms
        print(f"\n--- GUEST ROOMS ({len(result.guest_rooms)}) ---")
        for idx, room in enumerate(result.guest_rooms[:5], 1):
            print(f"\n{idx}. {room.get('room_name', 'N/A')} ({room.get('room_type', 'N/A')})")
            print(f"   Bed type: {room.get('bed_type', 'N/A')} ({room.get('bed_count', 'N/A')})")
            print(f"   Square feet: {room.get('square_feet', 'N/A')}")
            print(f"   Max occupancy: {room.get('max_occupancy', 'N/A')}")
        
        if len(result.guest_rooms) > 5:
            print(f"\n   ... and {len(result.guest_rooms) - 5} more guest rooms")
        
        # Summary
        print("\n" + "="*70)
        print("TEST COMPLETE")
        print("="*70)
        print(f"Status: {overview.get('scrape_status', 'UNKNOWN')}")
        print(f"Hotel: {overview.get('hotel_name', 'Unknown')}")
        print(f"Meeting rooms found: {len(result.meeting_rooms)}")
        print(f"Guest rooms found: {len(result.guest_rooms)}")
        print("="*70 + "\n")
        
        return True
        
    except Exception as e:
        logger.error(f"Test failed: {str(e)}", exc_info=True)
        print(f"\nERROR: {str(e)}")
        return False


if __name__ == '__main__':
    # Default test URLs - major hotel chains with good structure
    test_urls = [
        'https://www.marriott.com/en-us/hotels/nymc-new-york-marriott-marquis/overview/',
        'https://www.hilton.com/en/hotels/laxcvhf-hilton-los-angeles-airport/',
        'https://www.hyatt.com/en-US/hotel/illinois/hyatt-regency-chicago/chirc'
    ]
    
    # Allow custom URL from command line
    if len(sys.argv) > 1:
        url = sys.argv[1]
        headless = '--no-headless' not in sys.argv
        test_scraper(url, headless=headless)
    else:
        print("\nUsage: python test_hotels.py <hotel_url> [--no-headless]")
        print("\nExample URLs to test:")
        for idx, url in enumerate(test_urls, 1):
            print(f"  {idx}. {url}")
        print("\nTo test a specific URL:")
        print(f"  python test_hotels.py \"{test_urls[0]}\"")
        print("\nTo run with visible browser:")
        print(f"  python test_hotels.py \"{test_urls[0]}\" --no-headless")

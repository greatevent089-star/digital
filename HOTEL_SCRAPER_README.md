# Hotel Profile Scraper - Documentation

## Overview

An AI-powered web scraping agent that extracts detailed hotel profile information from URLs in an Excel file. The scraper collects hotel overview data, meeting room specifications, and guest room details, outputting structured data to a multi-sheet Excel workbook.

## Features

- **Multi-source Support**: Works with direct hotel websites and major booking platforms
- **Comprehensive Data Extraction**:
  - Hotel overview (name, address, amenities, contact info)
  - Meeting rooms (capacity, dimensions, A/V equipment)
  - Guest rooms (types, bed configurations, amenities)
- **Smart Scraping**: Automatically discovers related pages (meeting spaces, room details)
- **Excel Integration**: Read URLs from Excel/CSV, output to structured Excel workbook
- **Resume Support**: Skip already-scraped hotels to continue interrupted runs
- **Rate Limiting**: Respectful delays between requests
- **Error Handling**: Graceful failure handling with detailed logging

## Installation

### Prerequisites

- Python 3.8+
- Chrome browser (for Selenium WebDriver)

### Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install beautifulsoup4 selenium requests pandas openpyxl lxml webdriver-manager fake-useragent
```

## Quick Start

### 1. Create Input File

Create an Excel file with hotel URLs (e.g., `hotel_urls.xlsx`):

| Hotel URL |
|-----------|
| https://www.marriott.com/hotels/... |
| https://www.hilton.com/en/hotels/... |
| https://www.hyatt.com/hotel/... |

Or use the sample creation script:
```bash
python create_sample_input.py
```

### 2. Run the Scraper

Basic usage:
```bash
python hotel_main.py -i hotel_urls.xlsx -o hotel_data.xlsx
```

### 3. Review Results

The output Excel file (`hotel_data.xlsx`) contains three sheets:
- **Hotel Overview**: General hotel information
- **Meeting Rooms**: Conference and event space details
- **Guest Rooms**: Accommodation types and specifications

## Usage Guide

### Command-Line Options

```bash
python hotel_main.py [OPTIONS]
```

#### Required/Input Options

- `-i, --input <file>`: Input Excel/CSV file with hotel URLs
  - Default: `hotel_urls.xlsx`
  - Supports: `.xlsx`, `.xls`, `.csv`

- `-o, --output <file>`: Output Excel file
  - Default: `hotel_data.xlsx`

- `--url-column <name>`: Column name containing URLs
  - Default: Auto-detect (looks for "url" or "link" in column names)

- `--sheet <name>`: Excel sheet name to read from
  - Default: First sheet

#### Scraping Options

- `--no-headless`: Show browser window during scraping
  - Useful for debugging
  - Default: Headless mode (no window)

- `--resume`: Resume from previous run
  - Skips hotels already marked as SUCCESS in output file
  - Useful for handling interruptions

- `--max-hotels <n>`: Limit number of hotels to process
  - Useful for testing with a subset

### Examples

#### Basic scraping
```bash
python hotel_main.py -i hotels.xlsx -o results.xlsx
```

#### Specify URL column
```bash
python hotel_main.py -i hotels.xlsx -o results.xlsx --url-column "Hotel URL"
```

#### Resume interrupted scraping
```bash
python hotel_main.py -i hotels.xlsx -o results.xlsx --resume
```

#### Test with first 5 hotels
```bash
python hotel_main.py -i hotels.xlsx -o results.xlsx --max-hotels 5
```

#### Debug with visible browser
```bash
python hotel_main.py -i hotels.xlsx -o results.xlsx --no-headless
```

#### Read from CSV
```bash
python hotel_main.py -i hotels.csv -o results.xlsx
```

## Output Structure

### Sheet 1: Hotel Overview

Contains general hotel information with columns:

| Column | Description |
|--------|-------------|
| url | Original hotel URL |
| hotel_name | Name of the hotel |
| address | Full street address |
| city | City |
| state | State (2-letter code) |
| zip_code | ZIP code |
| phone | Contact phone number |
| email | Contact email |
| website | Hotel website domain |
| star_rating | Star rating (1-5) |
| parking | Parking available (Yes/No/N/A) |
| dining | Dining options available |
| fitness_center | Fitness center available |
| pool | Pool available |
| spa | Spa available |
| business_center | Business center available |
| wifi | WiFi available |
| airport_shuttle | Airport shuttle available |
| pet_friendly | Pets allowed |
| accessibility | ADA accessible |
| amenities | Full list of amenities |
| description | Hotel description |
| scrape_status | SUCCESS or FAILED |
| error_message | Error details (if failed) |

### Sheet 2: Meeting Rooms

Contains meeting/event space details with columns:

| Column | Description |
|--------|-------------|
| hotel_url | Reference to hotel |
| hotel_name | Hotel name |
| room_name | Meeting room name |
| room_type | Room type/category |
| capacity_theater | Theater-style capacity |
| capacity_classroom | Classroom-style capacity |
| capacity_banquet | Banquet-style capacity |
| capacity_reception | Reception/standing capacity |
| capacity_u_shape | U-shape capacity |
| capacity_boardroom | Boardroom-style capacity |
| square_feet | Room size in sq ft |
| dimensions | Room dimensions |
| ceiling_height | Ceiling height |
| av_equipment | A/V equipment available |
| wifi | WiFi in room |
| natural_light | Natural light available |
| divisible | Room is divisible |
| catering_available | Catering services available |
| amenities | Room amenities |
| notes | Additional notes |

### Sheet 3: Guest Rooms

Contains guest accommodation details with columns:

| Column | Description |
|--------|-------------|
| hotel_url | Reference to hotel |
| hotel_name | Hotel name |
| room_type | Room category (Standard, Suite, etc.) |
| room_name | Specific room name |
| number_of_rooms | Number of this room type |
| square_feet | Room size in sq ft |
| bed_type | Bed type (King, Queen, etc.) |
| bed_count | Number of beds |
| max_occupancy | Maximum guests |
| view_type | View type (City, Ocean, etc.) |
| bathroom_type | Bathroom configuration |
| amenities | Room amenities |
| description | Room description |
| price_range | Price range (if available) |

## Testing

### Test Single Hotel

```bash
python test_hotels.py "https://www.marriott.com/hotels/..."
```

With visible browser:
```bash
python test_hotels.py "https://www.marriott.com/hotels/..." --no-headless
```

## Configuration

### Modify Scraping Settings

Edit `hotel_config.py` to customize:

```python
# Delays and timeouts
HOTEL_REQUEST_DELAY = 3  # Seconds between requests
HOTEL_TIMEOUT = 20       # Page load timeout
HOTEL_MAX_RETRIES = 3    # Retry attempts

# Rate limiting
MIN_DELAY = 2
MAX_DELAY = 5

# Output file names
DEFAULT_INPUT_FILE = 'hotel_urls.xlsx'
DEFAULT_OUTPUT_FILE = 'hotel_data.xlsx'
```

### Customize Selectors

For better results with specific hotel websites, update `COMMON_SELECTORS` in `hotel_config.py`:

```python
COMMON_SELECTORS = {
    'hotel_name': [
        'h1.hotel-name',
        'h1.property-name',
        # Add site-specific selectors
    ],
    # ... more selectors
}
```

## Supported Platforms

The scraper works with most hotel websites using heuristic extraction. It has been tested with:

- Direct hotel websites (Marriott, Hilton, Hyatt, IHG, Radisson, etc.)
- Booking.com
- Expedia/Hotels.com
- TripAdvisor
- Generic hotel websites

## Troubleshooting

### No Data Extracted

1. Check if the hotel website is accessible
2. Try with `--no-headless` to see what's happening
3. Check `scraper.log` for detailed error messages
4. Some hotels may have anti-bot protection

### ChromeDriver Issues

```bash
# If ChromeDriver fails to install automatically
pip install --upgrade webdriver-manager
```

### Excel Read Errors

- Ensure input file is valid Excel (.xlsx, .xls) or CSV
- Check that the file is not open in another program
- Verify the URL column name or use `--url-column`

### Memory Issues

For large-scale scraping (100+ hotels):
- Process in batches using `--max-hotels`
- Use `--resume` to continue after each batch

## Advanced Usage

### Batch Processing Script

```python
import subprocess

# Process 10 hotels at a time
batch_size = 10
total_hotels = 50

for i in range(0, total_hotels, batch_size):
    subprocess.run([
        'python', 'hotel_main.py',
        '-i', 'hotel_urls.xlsx',
        '-o', 'hotel_data.xlsx',
        '--resume'
    ])
```

### Custom Data Processing

```python
import pandas as pd

# Read results
overview = pd.read_excel('hotel_data.xlsx', sheet_name='Hotel Overview')
meetings = pd.read_excel('hotel_data.xlsx', sheet_name='Meeting Rooms')
rooms = pd.read_excel('hotel_data.xlsx', sheet_name='Guest Rooms')

# Filter successful scrapes
successful = overview[overview['scrape_status'] == 'SUCCESS']

# Analyze meeting room capacity
meetings['total_capacity'] = meetings['capacity_theater'].replace('N/A', '0').astype(float)
avg_capacity = meetings.groupby('hotel_name')['total_capacity'].mean()
```

## Best Practices

1. **Start Small**: Test with 2-3 URLs before running full list
2. **Use Resume**: Always use `--resume` for large jobs
3. **Monitor Logs**: Check `scraper.log` for issues
4. **Respect Rate Limits**: Don't modify delays to be too aggressive
5. **Verify Results**: Spot-check extracted data for accuracy
6. **Batch Processing**: Process large lists in batches (10-20 at a time)

## Logging

Logs are written to `scraper.log` with detailed information:

- URLs being scraped
- Extraction results
- Error messages and stack traces
- Summary statistics

Log levels:
- INFO: Normal operation
- WARNING: Non-critical issues
- ERROR: Failed scrapes or exceptions

## Performance

Approximate scraping times:
- Simple hotel page: 10-20 seconds
- Hotel with meeting/room pages: 30-60 seconds
- Average: ~30 seconds per hotel

For 50 hotels: Expect 25-50 minutes

## Limitations

- JavaScript-heavy sites may not load all content
- Some hotels use anti-bot protection
- Data availability varies by website
- Meeting room data is often incomplete on public websites
- Price information is rarely available without booking flow

## Support

For issues or questions:
1. Check `scraper.log` for detailed errors
2. Run with `--no-headless` to debug visually
3. Test with `test_hotels.py` on a single URL
4. Verify input file format and URLs

## License

This tool is part of the lead generation system project.

## Credits

Built using:
- Selenium (web automation)
- BeautifulSoup4 (HTML parsing)
- pandas (data handling)
- openpyxl (Excel generation)

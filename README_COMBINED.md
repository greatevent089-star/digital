# Lead Generation & Hotel Scraping System

A comprehensive web scraping framework with two main components:
1. **Event Planner Lead Generation** - Scrapes contact information for event planners
2. **Hotel Profile Scraper** - Extracts detailed hotel information from URLs

## Table of Contents

- [Overview](#overview)
- [Installation](#installation)
- [Hotel Profile Scraper](#hotel-profile-scraper)
- [Event Planner Lead Generator](#event-planner-lead-generator)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Logging](#logging)
- [Contributing](#contributing)

## Overview

This project provides two powerful web scraping tools:

### 🏨 Hotel Profile Scraper (NEW)
Reads hotel URLs from Excel files and extracts:
- Hotel overview (name, address, amenities, contact)
- Meeting rooms (capacity, dimensions, equipment)
- Guest rooms (types, bed configurations, amenities)

**Output**: Structured Excel workbook with multiple sheets

### 📋 Event Planner Lead Generator
Scrapes event planner contact information from multiple sources:
- Yellow Pages
- Bing Search
- LinkedIn
- Event planning directories

**Output**: CSV file with leads (name, email, phone, location, LinkedIn)

## Installation

### Prerequisites
- Python 3.8+
- Chrome browser (for Selenium)

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd <repository-name>
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Verify setup:
```bash
python verify_setup.py
```

## Hotel Profile Scraper

### Quick Start

1. **Create input Excel file** with hotel URLs:
```bash
python create_sample_input.py
```

2. **Run the scraper**:
```bash
python hotel_main.py -i hotel_urls.xlsx -o hotel_data.xlsx
```

3. **Review results** in the output Excel file (3 sheets: Overview, Meeting Rooms, Guest Rooms)

### Command-Line Options

```bash
python hotel_main.py [OPTIONS]
```

**Options:**
- `-i, --input <file>`: Input Excel/CSV file (default: hotel_urls.xlsx)
- `-o, --output <file>`: Output Excel file (default: hotel_data.xlsx)
- `--url-column <name>`: Column name with URLs (default: auto-detect)
- `--sheet <name>`: Excel sheet to read from (default: first sheet)
- `--no-headless`: Show browser window (useful for debugging)
- `--resume`: Skip already-scraped hotels
- `--max-hotels <n>`: Limit number of hotels to process

### Usage Examples

#### Basic scraping
```bash
python hotel_main.py -i hotels.xlsx -o results.xlsx
```

#### Resume interrupted job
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

### Testing Single Hotel

```bash
python test_hotels.py "https://www.marriott.com/hotels/..."
```

### Output Structure

The Excel output contains three sheets:

**1. Hotel Overview**
- Basic info: name, address, contact
- Amenities: parking, dining, fitness, pool, spa, WiFi
- Services: business center, shuttle, accessibility

**2. Meeting Rooms**
- Room name and type
- Capacities: theater, classroom, banquet, reception, boardroom
- Dimensions and square footage
- Equipment and amenities

**3. Guest Rooms**
- Room types and names
- Bed configurations
- Square footage
- Max occupancy
- Room amenities

### Supported Hotel Platforms

- Direct hotel websites (Marriott, Hilton, Hyatt, IHG, Radisson, etc.)
- Booking.com
- Expedia/Hotels.com
- TripAdvisor
- Most hotel websites using standard markup

## Event Planner Lead Generator

### Quick Start

1. **Quick test** (single location):
```bash
python quick_test.py
```

2. **Full scraper** (multiple cities):
```bash
python main.py
```

3. **Custom search**:
```bash
python run_custom.py
```

### Configuration

Edit `config.py` to customize:

```python
SEARCH_KEYWORDS = [
    'event planner',
    'wedding planner',
    'corporate event planner',
    # Add more keywords
]

US_MAJOR_CITIES = [
    'New York NY',
    'Los Angeles CA',
    # Add more cities
]

REQUEST_DELAY = 2  # Delay between requests
OUTPUT_FILE = 'event_planners_leads.csv'
```

### Output Format

CSV file with columns:
- `name`: Business/person name
- `email`: Contact email
- `phone`: Contact phone
- `location`: City/location
- `linkedin_profile_link`: LinkedIn profile URL

### Data Sources

1. **Yellow Pages** - Business listings with contact info
2. **Bing Search** - Web search results for event planners
3. **LinkedIn** - Professional profiles and company pages
4. **Directories** - Specialized event planner directories

## Project Structure

```
.
├── hotel_main.py              # Hotel scraper entry point
├── hotel_scrapers.py          # Hotel scraping logic
├── hotel_utils.py             # Hotel data extraction utilities
├── hotel_config.py            # Hotel scraper configuration
├── test_hotels.py             # Hotel scraper test script
├── create_sample_input.py     # Create sample input Excel
│
├── main.py                    # Event planner scraper entry point
├── scrapers.py                # Event planner scraping logic
├── utils.py                   # Utility functions
├── config.py                  # Configuration settings
├── quick_test.py              # Quick test script
├── run_custom.py              # Custom search script
├── test_scrapers.py           # Unit tests
│
├── requirements.txt           # Python dependencies
├── HOTEL_SCRAPER_README.md    # Detailed hotel scraper docs
└── README.md                  # This file
```

## Requirements

### Python Packages

- **beautifulsoup4** (4.12.2) - HTML parsing
- **selenium** (4.15.2) - Web automation
- **requests** (2.31.0) - HTTP requests
- **pandas** (2.1.3) - Data manipulation
- **openpyxl** (3.1.2) - Excel file handling
- **lxml** (4.9.3) - XML/HTML parsing
- **webdriver-manager** (4.0.1) - ChromeDriver management
- **fake-useragent** (1.4.0) - User-agent rotation

### System Requirements

- Chrome browser
- 4GB+ RAM recommended
- Internet connection

## Configuration

### Hotel Scraper Settings

Edit `hotel_config.py`:

```python
# Scraping delays
HOTEL_REQUEST_DELAY = 3
HOTEL_TIMEOUT = 20
HOTEL_MAX_RETRIES = 3

# Rate limiting
MIN_DELAY = 2
MAX_DELAY = 5

# File paths
DEFAULT_INPUT_FILE = 'hotel_urls.xlsx'
DEFAULT_OUTPUT_FILE = 'hotel_data.xlsx'
```

### Event Scraper Settings

Edit `config.py`:

```python
REQUEST_DELAY = 2
MAX_RETRIES = 3
TIMEOUT = 15
OUTPUT_FILE = 'event_planners_leads.csv'
```

## Logging

Both scrapers log to `scraper.log`:

- **INFO**: Normal operation, progress updates
- **WARNING**: Non-critical issues (e.g., missing data)
- **ERROR**: Failed requests, exceptions

View logs:
```bash
tail -f scraper.log
```

## Best Practices

### For Hotel Scraping

1. Start with 2-3 test URLs
2. Use `--resume` for large batches
3. Process in batches of 10-20 hotels
4. Monitor `scraper.log` for issues
5. Use `--no-headless` for debugging

### For Event Planner Scraping

1. Test with single location first (`quick_test.py`)
2. Adjust delays if rate-limited
3. Validate output data quality
4. Deduplicate results regularly

## Troubleshooting

### Hotel Scraper

**No data extracted:**
- Check URL accessibility
- Run with `--no-headless` to debug
- Review `scraper.log`
- Some sites may have bot protection

**ChromeDriver errors:**
```bash
pip install --upgrade webdriver-manager
```

**Excel read errors:**
- Ensure file is not open in another program
- Check file format (.xlsx, .xls, .csv)
- Verify URL column name

### Event Planner Scraper

**No results:**
- Check internet connection
- Verify search keywords in `config.py`
- Review `scraper.log` for errors

**Rate limiting:**
- Increase `REQUEST_DELAY` in `config.py`
- Add random delays in code

## Performance

### Hotel Scraper
- Simple page: ~10-20 seconds
- With meeting/room pages: ~30-60 seconds
- Average: ~30 seconds/hotel
- 50 hotels: 25-50 minutes

### Event Planner Scraper
- Per city/keyword: ~2-5 minutes
- 10 cities × 3 keywords: ~60-150 minutes
- Depends on results per source

## Limitations

### Hotel Scraper
- JavaScript-heavy sites may not load fully
- Anti-bot protection may block access
- Data completeness varies by site
- Meeting room data often limited on public pages

### Event Planner Scraper
- LinkedIn requires public profiles
- Some directories may block automated access
- Email/phone not always available
- Results depend on search ranking

## Testing

### Run Unit Tests
```bash
python test_scrapers.py
```

### Test Hotel Scraper
```bash
python test_hotels.py "https://www.example-hotel.com"
```

### Test Event Scraper
```bash
python quick_test.py
```

## Advanced Usage

### Batch Processing Hotels

```python
import subprocess

batch_size = 10
for i in range(0, 50, batch_size):
    subprocess.run([
        'python', 'hotel_main.py',
        '-i', 'hotels.xlsx',
        '-o', 'results.xlsx',
        '--resume'
    ])
```

### Data Analysis

```python
import pandas as pd

# Read hotel data
overview = pd.read_excel('hotel_data.xlsx', sheet_name='Hotel Overview')
meetings = pd.read_excel('hotel_data.xlsx', sheet_name='Meeting Rooms')

# Analyze
successful = overview[overview['scrape_status'] == 'SUCCESS']
avg_meeting_capacity = meetings.groupby('hotel_name')['capacity_theater'].mean()
```

### Custom Event Search

```python
from scrapers import run_all_scrapers
from utils import deduplicate_leads

leads = run_all_scrapers('wedding planner', 'Miami FL')
unique_leads = deduplicate_leads(leads)
```

## Contributing

Contributions are welcome! Please:

1. Test your changes thoroughly
2. Follow existing code style
3. Update documentation
4. Add unit tests for new features

## Support

For issues:
1. Check `scraper.log`
2. Review documentation
3. Test with single URL/location
4. Verify configuration settings

## License

[Add your license information here]

## Acknowledgments

Built with:
- Selenium (web automation)
- BeautifulSoup4 (HTML parsing)
- pandas (data manipulation)
- openpyxl (Excel handling)

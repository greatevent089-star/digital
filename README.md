# Event Planner Lead Generation System

A Python-based lead generation agent that identifies and scrapes event planner contact information and LinkedIn profiles from across the USA.

## Features

- **Multi-Source Scraping**: Scrapes from business directories (Yellow Pages), search engines (Bing), LinkedIn profiles, and specialized event planning directories
- **Geographic Targeting**: Focuses on USA major cities and can be configured for all states
- **Comprehensive Data Collection**:
  - Business/Contact Name
  - Email Address (validated, real emails only)
  - Phone Number (normalized format)
  - Location (City, State)
  - LinkedIn Profile Links
- **Data Quality**:
  - Email validation (no auto-generated or fake emails)
  - Phone number normalization and validation
  - LinkedIn URL validation
  - Automatic deduplication
  - Data cleaning and formatting
- **Robust Scraping**:
  - Rate limiting to prevent blocking
  - Random user agent rotation
  - Retry logic with exponential backoff
  - Error handling and logging
  - Selenium for dynamic content

## Requirements

- Python 3.8+
- Chrome/Chromium browser (for Selenium)
- Internet connection

## Installation

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) Set API key as environment variable:
```bash
export API_KEY="cf43dc3b598da185fcedea7d341ae2cb"
```

## Usage

### Basic Usage

Run the scraper with default settings (searches top 10 US cities):

```bash
python main.py
```

### Output

The script generates:
- `event_planners_leads.csv` - CSV file with all collected leads
- `scraper.log` - Detailed log file with scraping progress and errors

### CSV Format

The output CSV contains the following columns:
- `name` - Business or contact person name
- `email` - Email address (validated)
- `phone` - Phone number (normalized format)
- `location` - City and State
- `linkedin_profile_link` - LinkedIn profile or company page URL

### Configuration

Edit `config.py` to customize:

- `SEARCH_KEYWORDS` - Keywords to search for (e.g., 'event planner', 'wedding planner')
- `US_MAJOR_CITIES` - Cities to target
- `US_STATES` - States to include
- `REQUEST_DELAY` - Delay between requests (default: 2 seconds)
- `MAX_RETRIES` - Number of retry attempts (default: 3)
- `OUTPUT_FILE` - Output CSV filename

### Example: Targeting Specific Cities

Edit `main.py` to change the cities:

```python
selected_cities = ['New York NY', 'Los Angeles CA', 'Chicago IL']
```

### Example: Adding More Keywords

Edit `config.py`:

```python
SEARCH_KEYWORDS = [
    'event planner',
    'wedding planner',
    'corporate event coordinator',
    'party planning services',
    'conference planner'
]
```

## Architecture

### Modules

1. **main.py** - Entry point, orchestrates scraping and data export
2. **scrapers.py** - Contains all scraper classes:
   - `YellowPagesScraper` - Scrapes Yellow Pages business listings
   - `BingSearchScraper` - Searches Bing for event planner websites
   - `LinkedInProfileScraper` - Finds LinkedIn profiles via search
   - `EventPlannerDirectoryScraper` - Scrapes specialized directories
3. **utils.py** - Utility functions:
   - Email/phone/URL validation
   - Data extraction and normalization
   - HTTP request handling
   - Deduplication
4. **config.py** - Configuration settings

### Data Flow

1. For each city and keyword combination:
   - Yellow Pages scraper finds business listings
   - Bing scraper searches for websites with contact info
   - LinkedIn scraper finds professional profiles
   - Directory scraper checks specialized event planning sites
2. All leads are collected and combined
3. Validation removes invalid entries
4. Deduplication removes duplicates
5. Clean data is exported to CSV

## Data Quality

The system ensures high-quality leads by:

- **Email Validation**: 
  - Regex pattern matching
  - Excludes test/example domains
  - Excludes generic patterns (info@, contact@, etc.)
  
- **Phone Validation**:
  - Must have at least 10 digits
  - Normalized to standard format
  
- **LinkedIn Validation**:
  - Must match LinkedIn URL pattern
  - Supports both personal and company profiles
  
- **Deduplication**:
  - Based on email, LinkedIn URL, and name
  - Case-insensitive matching

## Rate Limiting & Ethics

The scraper implements responsible scraping practices:

- 2+ second delay between requests
- Random user agent rotation
- Respects HTTP status codes
- Exponential backoff on failures
- Does not overwhelm servers

**Note**: Always ensure your web scraping complies with:
- Website Terms of Service
- robots.txt directives
- Local laws and regulations (e.g., GDPR, CCPA)
- Ethical scraping guidelines

## Troubleshooting

### Chrome Driver Issues

If Selenium fails to start:
```bash
# The script uses webdriver-manager which auto-downloads drivers
# If issues persist, manually install Chrome/Chromium
```

### No Results Found

- Check internet connection
- Verify cities are correctly formatted in config
- Review `scraper.log` for specific errors
- Some sites may block automated access

### Timeout Errors

- Increase `TIMEOUT` in config.py
- Increase `REQUEST_DELAY` for slower connections

## Limitations

- LinkedIn direct scraping is limited (uses search results instead)
- Some business websites may not have public contact info
- Rate limiting means scraping takes time
- Results depend on data availability in sources

## Future Enhancements

- Email verification/validation service integration
- Social media profile discovery
- Company size and employee count
- Website traffic estimation
- Automated email outreach (as mentioned in requirements)

## API Key

The provided API key (`cf43dc3b598da185fcedea7d341ae2cb`) is configured in `config.py`. This can be used for future integrations with:
- Email verification services
- Data enrichment APIs
- LinkedIn API access
- Other third-party services

## Legal Disclaimer

This tool is provided for legitimate business development purposes. Users are responsible for:
- Complying with all applicable laws and regulations
- Respecting website Terms of Service
- Following data privacy regulations (GDPR, CCPA, etc.)
- Obtaining necessary consent before contacting leads
- Using scraped data ethically and legally

## License

This project is provided as-is for business development purposes.

## Support

For issues or questions:
1. Check `scraper.log` for detailed error messages
2. Review the configuration in `config.py`
3. Ensure all dependencies are installed correctly
4. Verify Python version compatibility (3.8+)

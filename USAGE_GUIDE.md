# Usage Guide - Event Planner Lead Generation System

## Quick Start

### 1. Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### 2. Run Quick Test

Test the scraper with a single location:

```bash
python quick_test.py
```

This will:
- Search for event planners in New York
- Display sample results
- Save results to `quick_test_results.csv`
- Help verify everything is working correctly

### 3. Run Full Scraper

Run the complete lead generation system:

```bash
python main.py
```

This will:
- Search across 10 major US cities
- Use multiple data sources
- Generate `event_planners_leads.csv` with all leads
- Create detailed logs in `scraper.log`

## Customization

### Change Target Cities

Edit `main.py`, line ~81:

```python
# Use only specific cities
selected_cities = ['New York NY', 'Los Angeles CA', 'Miami FL']

# Or use more cities
selected_cities = US_MAJOR_CITIES[:20]  # Top 20 cities

# Or use all configured cities
selected_cities = US_MAJOR_CITIES
```

### Change Search Keywords

Edit `main.py`, line ~82:

```python
# Use specific keywords
selected_keywords = ['wedding planner', 'corporate event planner']

# Or use all keywords
selected_keywords = SEARCH_KEYWORDS
```

### Add More Cities

Edit `config.py`, add to `US_MAJOR_CITIES`:

```python
US_MAJOR_CITIES = [
    'New York NY',
    'Los Angeles CA',
    # Add your cities here
    'Your City State',
]
```

### Adjust Scraping Speed

Edit `config.py`:

```python
REQUEST_DELAY = 3  # Increase for slower, safer scraping
REQUEST_DELAY = 1  # Decrease for faster (but riskier) scraping
```

## Output Files

After running, you'll get:

1. **event_planners_leads.csv** - All leads with contact information
   - Columns: name, email, phone, location, linkedin_profile_link
   - Can be opened in Excel, Google Sheets, or any CSV viewer

2. **scraper.log** - Detailed execution log
   - Shows progress for each city/keyword
   - Contains error messages if any
   - Useful for debugging

## Understanding Results

### CSV Fields

- **name**: Business or contact person name
- **email**: Email address (validated, no fake emails)
- **phone**: Phone number in format (XXX) XXX-XXXX
- **location**: City and State
- **linkedin_profile_link**: LinkedIn URL or "N/A"

### Data Quality Notes

- "N/A" means that field was not found
- All emails are validated (no test@example.com type emails)
- Phone numbers are normalized to standard format
- LinkedIn URLs are validated
- Duplicates are automatically removed

## Common Scenarios

### Scenario 1: Target Specific State

```python
# In main.py, replace city selection with:
selected_cities = [city for city in US_MAJOR_CITIES if 'CA' in city]
```

### Scenario 2: Focus on Wedding Planners

```python
# In main.py:
selected_keywords = ['wedding planner']
```

### Scenario 3: Quick Small Sample

```python
# In main.py:
selected_cities = US_MAJOR_CITIES[:3]  # Just 3 cities
selected_keywords = SEARCH_KEYWORDS[:1]  # Just 1 keyword
```

### Scenario 4: Large Scale Scraping

```python
# In main.py:
selected_cities = US_MAJOR_CITIES  # All cities
selected_keywords = SEARCH_KEYWORDS  # All keywords

# In config.py:
REQUEST_DELAY = 3  # Safer with more delay
```

## Troubleshooting

### Problem: No results found

**Solutions:**
1. Check internet connection
2. Run `quick_test.py` first to verify setup
3. Check `scraper.log` for specific errors
4. Try increasing `TIMEOUT` in config.py

### Problem: Chrome driver errors

**Solutions:**
1. Install/update Chrome browser
2. Script will auto-download driver via webdriver-manager
3. If fails, manually install: `pip install --upgrade webdriver-manager`

### Problem: Too slow

**Solutions:**
1. Reduce number of cities: `selected_cities = US_MAJOR_CITIES[:5]`
2. Reduce keywords: `selected_keywords = SEARCH_KEYWORDS[:2]`
3. Decrease REQUEST_DELAY (but may get blocked)

### Problem: Getting blocked by websites

**Solutions:**
1. Increase `REQUEST_DELAY` in config.py
2. Reduce number of pages scraped per site
3. Run scraping in smaller batches

## Advanced Usage

### Running Unit Tests

```bash
python test_scrapers.py
```

This validates all utility functions are working correctly.

### Custom Search Query

Modify `scrapers.py` to add custom search logic:

```python
# Add to run_all_scrapers function
custom_leads = custom_scraper.scrape(keyword, location)
all_leads.extend(custom_leads)
```

### Export to Other Formats

```python
# In main.py, after CSV export:
df.to_excel('leads.xlsx', index=False)  # Excel
df.to_json('leads.json', orient='records')  # JSON
```

## Data Sources

The scraper pulls from:

1. **Yellow Pages** - Business directory listings
2. **Bing Search** - Web search for event planner sites
3. **LinkedIn** - Professional profiles (via search)
4. **Event Directories** - Specialized event planning directories

Each source provides different types of data:
- Yellow Pages: phone, location, sometimes email
- Bing: website links, then extracts contact info
- LinkedIn: professional profiles, names, locations
- Directories: comprehensive business information

## Best Practices

1. **Start Small**: Run `quick_test.py` first
2. **Incremental**: Start with 5 cities, then scale up
3. **Monitor Logs**: Check `scraper.log` regularly
4. **Rate Limiting**: Don't decrease delays too much
5. **Legal Compliance**: Ensure usage complies with local laws
6. **Verify Data**: Manually check sample of results

## Performance Expectations

- **Per City/Keyword**: 2-5 minutes
- **10 Cities x 3 Keywords**: 60-150 minutes
- **Expected Leads**: 50-200 per city (varies greatly)
- **Valid Contact Rate**: 30-60% have email or phone

## Next Steps

After collecting leads:

1. **Clean Data**: Review CSV, remove any unwanted entries
2. **Enrich**: Add notes, company size, etc.
3. **Segment**: Group by location, type of event planning
4. **CRM Import**: Import into your CRM system
5. **Outreach**: Plan email/phone outreach strategy

## Support

Check these resources:
1. `README.md` - Full documentation
2. `scraper.log` - Execution logs
3. Code comments in source files
4. Test files for examples

## Legal & Ethical Considerations

- Use data only for legitimate business purposes
- Comply with CAN-SPAM Act for email outreach
- Respect opt-out requests
- Follow GDPR/CCPA for data handling
- Don't scrape excessively (respect rate limits)
- Review websites' Terms of Service

## Tips for Better Results

1. **Vary Keywords**: Different keywords find different businesses
2. **Multiple Cities**: Same business may appear in multiple cities
3. **Check LinkedIn**: LinkedIn results often have best professional info
4. **Website Scraping**: If lead has website, visit it for more details
5. **Manual Verification**: Verify key leads manually before outreach

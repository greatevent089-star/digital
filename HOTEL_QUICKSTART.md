# Hotel Scraper - Quick Start Guide

## 5-Minute Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Create Input File

Option A - Use provided sample script:
```bash
python create_sample_input.py
```

Option B - Create manually in Excel:
```
| Hotel URL                                              |
|--------------------------------------------------------|
| https://www.marriott.com/hotels/...                   |
| https://www.hilton.com/en/hotels/...                  |
| https://www.hyatt.com/hotel/...                       |
```

Save as `hotel_urls.xlsx`

### 3. Run Scraper
```bash
python hotel_main.py -i hotel_urls.xlsx -o hotel_data.xlsx
```

### 4. Review Results

Open `hotel_data.xlsx` - contains 3 sheets:
- **Hotel Overview**: Basic info and amenities
- **Meeting Rooms**: Conference/event spaces
- **Guest Rooms**: Room types and details

## Common Commands

### Test with few hotels
```bash
python hotel_main.py -i hotels.xlsx -o data.xlsx --max-hotels 3
```

### Resume interrupted job
```bash
python hotel_main.py -i hotels.xlsx -o data.xlsx --resume
```

### Debug with visible browser
```bash
python hotel_main.py -i hotels.xlsx -o data.xlsx --no-headless
```

### Test single URL
```bash
python test_hotels.py "https://www.marriott.com/hotels/nymc-new-york-marriott-marquis/overview/"
```

## Input File Format

### Required
- One column with hotel URLs
- URLs must start with `http://` or `https://`

### Supported Formats
- Excel (.xlsx, .xls)
- CSV (.csv)

### Example
```
URL,Hotel Name,Notes
https://www.marriott.com/...,Marriott Marquis,Priority
https://www.hilton.com/...,Hilton LAX,
```

## What Gets Scraped

### Hotel Overview (per hotel)
- Name, address, location
- Phone, email, website
- Star rating
- Amenities (parking, dining, fitness, pool, spa, WiFi, etc.)
- Description

### Meeting Rooms (multiple per hotel)
- Room name/type
- Capacities (theater, classroom, banquet, reception, boardroom)
- Square footage
- Dimensions
- Equipment/amenities

### Guest Rooms (multiple per hotel)
- Room type/name
- Bed type and count
- Square footage
- Max occupancy
- Amenities

## Expected Results

### Performance
- ~30 seconds per hotel average
- 20 hotels ≈ 10-15 minutes
- 50 hotels ≈ 25-50 minutes

### Success Rate
- Direct hotel websites: 80-90%
- Booking platforms: 70-80%
- Generic sites: 60-70%

Note: Success depends on website structure and accessibility

## Troubleshooting

### "No valid URLs found"
→ Check URLs start with http:// or https://

### "Module not found" error
→ Run: `pip install -r requirements.txt`

### No data extracted
→ Try: `python hotel_main.py ... --no-headless` to see browser

### ChromeDriver issues
→ Run: `pip install --upgrade webdriver-manager`

### Excel file locked
→ Close Excel before running scraper

## Tips

1. **Start small**: Test with 2-3 URLs first
2. **Use resume**: For large lists, use `--resume` flag
3. **Check logs**: Review `scraper.log` for details
4. **Batch processing**: Process 10-20 hotels at a time
5. **Verify data**: Spot-check a few results for accuracy

## Getting Help

1. Check `scraper.log` for error details
2. Run with `--no-headless` to see what's happening
3. Test single URL with `test_hotels.py`
4. Review full documentation in `HOTEL_SCRAPER_README.md`

## Next Steps

- Read `HOTEL_SCRAPER_README.md` for detailed docs
- Adjust settings in `hotel_config.py`
- Customize selectors for specific hotel websites
- Integrate with your data pipeline

## Advanced Usage

### Process in batches
```bash
# First batch
python hotel_main.py -i hotels.xlsx -o data.xlsx --max-hotels 20

# Continue from where you left off
python hotel_main.py -i hotels.xlsx -o data.xlsx --resume
```

### Specify column name
```bash
python hotel_main.py -i hotels.xlsx -o data.xlsx --url-column "Hotel URL"
```

### Read from specific sheet
```bash
python hotel_main.py -i hotels.xlsx -o data.xlsx --sheet "Hotels to Scrape"
```

### Analyze results
```python
import pandas as pd

# Load data
overview = pd.read_excel('hotel_data.xlsx', sheet_name='Hotel Overview')
meetings = pd.read_excel('hotel_data.xlsx', sheet_name='Meeting Rooms')

# Filter successful
successful = overview[overview['scrape_status'] == 'SUCCESS']
print(f"Success rate: {len(successful)/len(overview)*100:.1f}%")

# Analyze capacity
avg_capacity = meetings.groupby('hotel_name')['capacity_theater'].apply(
    lambda x: pd.to_numeric(x, errors='coerce').mean()
)
```

## Support

For issues or questions:
- Check `scraper.log` for errors
- Run test script: `python test_hotels.py <url>`
- Review documentation: `HOTEL_SCRAPER_README.md`

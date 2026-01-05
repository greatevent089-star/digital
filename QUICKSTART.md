# Quick Start Guide

Get up and running with the Event Planner Lead Generation Agent in 5 minutes!

## 🚀 Fast Track

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run quick test
python3 quick_test.py

# 3. Run full scraper
python3 main.py

# 4. Get your leads
cat event_planners_leads.csv
```

## 📋 What You Get

After running, you'll have a CSV file with:

- **Business Names** - Event planning companies
- **Email Addresses** - Verified, real email contacts
- **Phone Numbers** - Formatted phone contacts
- **Locations** - City and State information
- **LinkedIn Profiles** - Professional profile links

## 🎯 Common Use Cases

### Use Case 1: Quick Sample (5 minutes)

```bash
python3 quick_test.py
```

**Output:** ~20-50 leads from New York City
**File:** `quick_test_results.csv`

### Use Case 2: Major Cities (1-2 hours)

```bash
python3 main.py
```

**Output:** ~200-500 leads from 10 major cities
**File:** `event_planners_leads.csv`

### Use Case 3: Custom Search

Edit `run_custom.py`:
```python
keywords = ['wedding planner', 'corporate event planner']
locations = ['Miami FL', 'Orlando FL', 'Tampa FL']
```

Run:
```bash
python3 run_custom.py
```

**Output:** Custom targeted leads
**File:** `custom_event_planners.csv`

## ⚙️ Customization

### Change Target Cities

Edit `main.py` (line 81):
```python
selected_cities = ['New York NY', 'Los Angeles CA', 'Chicago IL']
```

### Change Keywords

Edit `main.py` (line 82):
```python
selected_keywords = ['wedding planner', 'corporate event planner']
```

### Adjust Speed

Edit `config.py`:
```python
REQUEST_DELAY = 3  # Slower, safer (recommended)
REQUEST_DELAY = 1  # Faster, riskier
```

## 📊 Understanding Output

### CSV Format
```csv
name,email,phone,location,linkedin_profile_link
Elite Events Co,info@eliteevents.com,(555) 123-4567,New York NY,https://linkedin.com/company/elite-events
```

### Field Meanings
- **N/A** - Information not found
- **Valid Email** - Passed validation checks
- **(XXX) XXX-XXXX** - Normalized phone format
- **linkedin.com/...** - Validated LinkedIn URL

## 🔍 Data Sources

The scraper searches:
1. **Yellow Pages** - Business directories
2. **Bing Search** - General web search
3. **LinkedIn** - Professional networks
4. **Event Directories** - Industry-specific sites

## 📈 Expected Results

| Cities | Keywords | Time | Expected Leads |
|--------|----------|------|----------------|
| 1 | 1 | 5 min | 20-50 |
| 5 | 2 | 30 min | 100-200 |
| 10 | 3 | 2 hrs | 200-500 |
| 20 | 5 | 5 hrs | 500-1000 |

*Results vary based on data availability*

## ✅ Quality Checks

The system automatically:
- ✓ Validates email formats
- ✓ Removes fake emails (test@example.com)
- ✓ Normalizes phone numbers
- ✓ Validates LinkedIn URLs
- ✓ Removes duplicates
- ✓ Filters out missing data

## 🛠️ Troubleshooting

### No results found?
- Check internet connection
- Try `quick_test.py` first
- Review `scraper.log` for errors

### Chrome driver errors?
- Install Chrome browser
- Run: `pip install --upgrade webdriver-manager`

### Import errors?
- Install dependencies: `pip install -r requirements.txt`
- Use virtual environment

### Too slow?
- Reduce cities/keywords
- Decrease `REQUEST_DELAY` (risky)
- Run in batches

## 📚 Documentation

- **README.md** - Complete documentation
- **USAGE_GUIDE.md** - Detailed usage instructions
- **INSTALLATION.md** - Installation help
- **PROJECT_SUMMARY.md** - Technical overview
- **scraper.log** - Execution logs

## 🎓 Learning Path

1. **Beginner**: Run `quick_test.py` → Review CSV
2. **Intermediate**: Run `main.py` → Customize config
3. **Advanced**: Edit scrapers → Add data sources

## 🔐 Best Practices

### Before Scraping
- [ ] Read documentation
- [ ] Run quick test first
- [ ] Understand output format
- [ ] Have Chrome installed

### During Scraping
- [ ] Monitor progress in terminal
- [ ] Check scraper.log for errors
- [ ] Don't interrupt long runs
- [ ] Be patient (rate limiting)

### After Scraping
- [ ] Review CSV output
- [ ] Verify sample of leads
- [ ] Remove duplicates/errors
- [ ] Comply with outreach laws

## 🚨 Important Notes

### Legal Compliance
- Use for legitimate business purposes only
- Follow CAN-SPAM Act for emails
- Respect data privacy laws (GDPR, CCPA)
- Obtain consent before marketing

### Ethical Scraping
- Rate limiting prevents server overload
- Respects robots.txt when applicable
- No excessive requests
- Graceful error handling

### Data Quality
- Not all businesses have public contact info
- Email/phone may be outdated
- LinkedIn profiles may be inactive
- Manual verification recommended

## 💡 Pro Tips

1. **Start Small** - Test with 1-2 cities first
2. **Verify Samples** - Manually check 10-20 leads
3. **Batch Processing** - Run multiple small batches
4. **Regular Updates** - Re-run monthly for fresh leads
5. **CRM Integration** - Import CSV to your CRM
6. **Enrich Data** - Add notes, company info manually
7. **Segment Leads** - Group by location or type
8. **Follow Up** - Track outreach responses

## 🎯 Next Steps

After getting your leads:

1. **Import to CRM**
   - Salesforce, HubSpot, Pipedrive, etc.
   - Use CSV import feature

2. **Enrich Data**
   - Add company size, revenue
   - Research event specialties
   - Note website quality

3. **Segment**
   - By location
   - By event type (wedding, corporate, etc.)
   - By data completeness

4. **Plan Outreach**
   - Email campaigns
   - Cold calling
   - LinkedIn connections
   - Direct mail

5. **Track Results**
   - Response rates
   - Conversion rates
   - Lead quality
   - ROI

## 🆘 Getting Help

**Issue: Script not running**
```bash
# Check Python version
python3 --version

# Reinstall dependencies
pip install -r requirements.txt

# Run test
python3 test_scrapers.py
```

**Issue: No Chrome driver**
```bash
# Install Chrome
# Ubuntu: sudo apt install chromium-browser
# Mac: brew install --cask google-chrome
# Windows: Download from google.com/chrome
```

**Issue: Import errors**
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 📞 Support Resources

1. Check `scraper.log` for detailed errors
2. Review documentation files
3. Run unit tests: `python3 test_scrapers.py`
4. Verify Chrome installation
5. Check internet connection

## ✨ Success!

You're now ready to generate event planner leads! 

**Remember:**
- Start with `quick_test.py`
- Review results before scaling
- Customize for your needs
- Use data ethically and legally
- Monitor quality over quantity

**Happy Lead Hunting! 🎉**

---

*For detailed information, see README.md and USAGE_GUIDE.md*

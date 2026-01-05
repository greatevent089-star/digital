# 🚀 START HERE - Event Planner Lead Generation Agent

Welcome! This is a complete lead generation system for finding event planner contacts across the USA.

## ⚡ 3-Step Quick Start

### Step 1: Install
```bash
pip install -r requirements.txt
```

### Step 2: Test
```bash
python3 quick_test.py
```

### Step 3: Run
```bash
python3 main.py
```

**That's it!** You'll get a CSV file with event planner leads including emails, phones, and LinkedIn profiles.

---

## 📂 What's Included

### Core Features
✅ Scrapes from multiple sources (Yellow Pages, Bing, LinkedIn, Directories)
✅ USA-focused targeting (major cities)
✅ Real email validation (no fake emails)
✅ Phone number normalization
✅ LinkedIn profile discovery
✅ Automatic deduplication
✅ CSV export ready for CRM import

### Data You'll Get
- **Business Names** - Event planning companies
- **Email Addresses** - Validated contact emails
- **Phone Numbers** - Formatted US phone numbers
- **Locations** - City and State
- **LinkedIn URLs** - Professional profiles

---

## 📚 Documentation Guide

**New to the project?**
1. **QUICKSTART.md** ← Read this first! (5-minute guide)
2. **README.md** ← Complete documentation
3. **INSTALLATION.md** ← If you have install issues

**Want to customize?**
1. **USAGE_GUIDE.md** ← How to change cities, keywords, etc.
2. **config.py** ← Edit configuration directly

**Technical details?**
1. **PROJECT_SUMMARY.md** ← Architecture and implementation
2. **INDEX.md** ← File structure and navigation

---

## 🎯 Common Tasks

### Get a quick sample (5 minutes)
```bash
python3 quick_test.py
```
Output: `quick_test_results.csv` (~20-50 leads from NYC)

### Full scraping run (1-2 hours)
```bash
python3 main.py
```
Output: `event_planners_leads.csv` (~200-500 leads from 10 cities)

### Custom search (your choice of cities)
1. Edit `run_custom.py` - change keywords and cities
2. Run: `python3 run_custom.py`
3. Output: `custom_event_planners.csv`

### Run tests
```bash
python3 test_scrapers.py
```

---

## ⚙️ Quick Customization

### Change target cities
Edit `main.py`, line 81:
```python
selected_cities = ['Miami FL', 'Orlando FL', 'Tampa FL']
```

### Change search keywords
Edit `main.py`, line 82:
```python
selected_keywords = ['wedding planner', 'corporate event planner']
```

### Adjust scraping speed
Edit `config.py`:
```python
REQUEST_DELAY = 3  # Increase for slower, safer scraping
```

---

## 📊 What to Expect

| Run Type | Time | Expected Leads |
|----------|------|----------------|
| Quick test | 5 min | 20-50 |
| Standard (10 cities) | 2 hrs | 200-500 |
| Full (30 cities) | 5+ hrs | 500-1000+ |

**Note:** Results vary based on data availability in sources.

---

## ✅ Quality Assurance

The system automatically:
- ✓ Validates all email addresses (removes fake/test emails)
- ✓ Normalizes phone numbers to standard format
- ✓ Validates LinkedIn URLs
- ✓ Removes duplicate entries
- ✓ Handles missing data gracefully (shows "N/A")
- ✓ Logs all activities for debugging

---

## 🛠️ Troubleshooting

### Problem: Import errors
```bash
pip install -r requirements.txt
```

### Problem: Chrome driver errors
Install Chrome browser from: https://www.google.com/chrome/

### Problem: No results
- Check internet connection
- Review `scraper.log` for errors
- Try `quick_test.py` first

### Problem: Too slow
- Reduce number of cities in `main.py`
- Or run in smaller batches

**More help:** See INSTALLATION.md or USAGE_GUIDE.md

---

## 📁 Output Files

After running, you'll find:

### event_planners_leads.csv
```csv
name,email,phone,location,linkedin_profile_link
ABC Events,contact@abcevents.com,(555) 123-4567,New York NY,https://linkedin.com/company/abc-events
```

### scraper.log
Detailed execution log with progress and any errors.

---

## 🎓 Next Steps

1. ✅ Install dependencies
2. ✅ Run quick test
3. ✅ Review output CSV
4. → Import to your CRM (Salesforce, HubSpot, etc.)
5. → Plan your outreach strategy
6. → Start connecting with leads!

---

## 📞 Need Help?

1. **Installation issues?** → Read INSTALLATION.md
2. **How to use?** → Read QUICKSTART.md
3. **Want to customize?** → Read USAGE_GUIDE.md
4. **Technical details?** → Read PROJECT_SUMMARY.md
5. **File navigation?** → Read INDEX.md
6. **Errors?** → Check scraper.log

---

## ⚖️ Important Notes

### Legal & Ethical Use
- ✓ Use for legitimate business development
- ✓ Comply with CAN-SPAM Act (email marketing)
- ✓ Follow GDPR/CCPA (data privacy)
- ✓ Respect opt-out requests
- ✓ Don't send spam

### Best Practices
- Start with a small test
- Verify sample leads manually
- Use rate limiting (don't scrape too fast)
- Store data securely
- Track outreach responses

---

## 🎉 Success!

You're all set! Start with:
```bash
python3 quick_test.py
```

Review the results, then scale up with:
```bash
python3 main.py
```

**Happy Lead Hunting! 🎯**

---

## 📖 Documentation Map

```
START_HERE.md ← You are here!
    ↓
QUICKSTART.md ← Read this next (detailed quick start)
    ↓
README.md ← Complete reference documentation
    ↓
USAGE_GUIDE.md ← Customization and advanced usage
    ↓
PROJECT_SUMMARY.md ← Technical details
```

**Installation help:** INSTALLATION.md
**File guide:** INDEX.md

---

*Last updated: 2024*
*Branch: feat-leadgen-event-planners-us*

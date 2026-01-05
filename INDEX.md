# Event Planner Lead Generation Agent - File Index

## 📁 Project Structure

```
/home/engine/project/
├── Core Application Files
│   ├── main.py                    # Main entry point
│   ├── scrapers.py                # Scraper implementations
│   ├── utils.py                   # Utility functions
│   └── config.py                  # Configuration settings
│
├── Executable Scripts
│   ├── quick_test.py              # Quick test script
│   ├── run_custom.py              # Custom search script
│   ├── test_scrapers.py           # Unit tests
│   └── setup.sh                   # Installation script
│
├── Configuration Files
│   ├── requirements.txt           # Python dependencies
│   ├── .gitignore                 # Git ignore rules
│   └── example_output.csv         # Sample output
│
└── Documentation
    ├── QUICKSTART.md              # Quick start guide (START HERE!)
    ├── README.md                  # Complete documentation
    ├── INSTALLATION.md            # Installation guide
    ├── USAGE_GUIDE.md             # Detailed usage instructions
    ├── PROJECT_SUMMARY.md         # Technical overview
    └── INDEX.md                   # This file
```

## 🎯 Where to Start

### For New Users
1. **QUICKSTART.md** - Get running in 5 minutes
2. **INSTALLATION.md** - Setup instructions
3. **README.md** - Full documentation

### For Developers
1. **PROJECT_SUMMARY.md** - Technical architecture
2. **config.py** - Configuration options
3. **scrapers.py** - Scraper implementations

## 📄 File Descriptions

### Core Application Files

#### main.py
- **Purpose**: Main entry point for the application
- **What it does**:
  - Orchestrates scraping across multiple cities/keywords
  - Validates and cleans collected leads
  - Exports data to CSV
  - Displays statistics
- **Run with**: `python3 main.py`
- **Output**: `event_planners_leads.csv`

#### scrapers.py
- **Purpose**: Contains all web scraper implementations
- **Classes**:
  - `BaseScraper` - Base class with shared functionality
  - `YellowPagesScraper` - Scrapes Yellow Pages
  - `BingSearchScraper` - Searches Bing for websites
  - `LinkedInProfileScraper` - Finds LinkedIn profiles
  - `EventPlannerDirectoryScraper` - Scrapes directories
- **Key function**: `run_all_scrapers()` - Runs all scrapers

#### utils.py
- **Purpose**: Utility functions for data processing
- **Key functions**:
  - `validate_email()` - Email validation
  - `validate_phone()` - Phone validation
  - `validate_linkedin_url()` - LinkedIn URL validation
  - `extract_emails_from_text()` - Extract emails
  - `extract_phones_from_text()` - Extract phones
  - `deduplicate_leads()` - Remove duplicates
  - `scrape_website_for_contacts()` - Scrape contact info

#### config.py
- **Purpose**: Configuration settings
- **Contains**:
  - Search keywords
  - US cities and states
  - Request delays and timeouts
  - User agents
  - Output file settings
  - API key
- **Customize**: Edit this file for different searches

### Executable Scripts

#### quick_test.py
- **Purpose**: Quick test with single location
- **What it does**: Tests "event planner" in "New York NY"
- **Run with**: `python3 quick_test.py`
- **Output**: `quick_test_results.csv`
- **Use when**: Testing setup, verifying functionality

#### run_custom.py
- **Purpose**: Custom search with specific parameters
- **What it does**: Runs scraper with custom keywords/locations
- **Run with**: `python3 run_custom.py`
- **Output**: `custom_event_planners.csv`
- **Use when**: Need specific cities or keywords
- **Customize**: Edit keywords and locations in file

#### test_scrapers.py
- **Purpose**: Unit tests for utility functions
- **What it does**: Tests validation, extraction, deduplication
- **Run with**: `python3 test_scrapers.py`
- **Output**: Test results to console
- **Use when**: Verifying code changes, debugging

#### setup.sh
- **Purpose**: Automated installation script
- **What it does**:
  - Checks Python version
  - Creates virtual environment
  - Installs dependencies
  - Verifies Chrome installation
  - Runs optional quick test
- **Run with**: `./setup.sh`
- **Use when**: First-time setup

### Configuration Files

#### requirements.txt
- **Purpose**: Python package dependencies
- **Contains**: List of required packages with versions
- **Install with**: `pip install -r requirements.txt`
- **Update**: Modify versions or add new packages

#### .gitignore
- **Purpose**: Specifies files Git should ignore
- **Ignores**:
  - Python cache files
  - Virtual environments
  - Output CSV files
  - Log files
  - IDE settings
- **Customize**: Add more patterns as needed

#### example_output.csv
- **Purpose**: Sample output format
- **Shows**: Example of expected CSV structure
- **Use for**: Understanding output format

### Documentation Files

#### QUICKSTART.md ⭐ START HERE
- **Purpose**: Get up and running quickly
- **Audience**: All users
- **Contains**:
  - 5-minute setup guide
  - Common use cases
  - Quick customization
  - Troubleshooting
- **Read first**: Best starting point

#### README.md
- **Purpose**: Complete project documentation
- **Audience**: All users
- **Contains**:
  - Feature overview
  - Installation instructions
  - Usage examples
  - Configuration guide
  - Architecture details
  - Troubleshooting
- **Comprehensive**: Full reference guide

#### INSTALLATION.md
- **Purpose**: Detailed installation instructions
- **Audience**: Users having installation issues
- **Contains**:
  - Prerequisites
  - Installation methods
  - Troubleshooting
  - Verification steps
  - System requirements
- **Use when**: Installation problems

#### USAGE_GUIDE.md
- **Purpose**: Detailed usage instructions
- **Audience**: Active users customizing the tool
- **Contains**:
  - Customization examples
  - Common scenarios
  - Advanced usage
  - Best practices
  - Tips and tricks
- **Use when**: Need to customize or optimize

#### PROJECT_SUMMARY.md
- **Purpose**: Technical project overview
- **Audience**: Developers, technical users
- **Contains**:
  - Architecture details
  - Scraper implementations
  - Data flow
  - Performance metrics
  - Future enhancements
- **Use when**: Understanding internals

#### INDEX.md (This File)
- **Purpose**: Project navigation guide
- **Audience**: All users
- **Contains**:
  - File structure
  - File descriptions
  - Navigation guide
- **Use when**: Finding specific files/info

## 🚀 Common Workflows

### Workflow 1: First Time Setup
```
1. Read QUICKSTART.md
2. Run ./setup.sh or pip install -r requirements.txt
3. Run python3 quick_test.py
4. Review quick_test_results.csv
```

### Workflow 2: Standard Usage
```
1. (Optional) Edit config.py
2. Run python3 main.py
3. Wait for completion
4. Review event_planners_leads.csv
```

### Workflow 3: Custom Search
```
1. Edit run_custom.py (keywords and locations)
2. Run python3 run_custom.py
3. Review custom_event_planners.csv
```

### Workflow 4: Troubleshooting
```
1. Run python3 test_scrapers.py
2. Check scraper.log
3. Read INSTALLATION.md or USAGE_GUIDE.md
4. Review error messages
```

### Workflow 5: Development
```
1. Read PROJECT_SUMMARY.md
2. Review scrapers.py and utils.py
3. Make changes
4. Run python3 test_scrapers.py
5. Test with python3 quick_test.py
```

## 📊 Output Files (Generated)

These files are created when you run the scripts:

### event_planners_leads.csv
- **Created by**: main.py
- **Contains**: All collected leads
- **Format**: name, email, phone, location, linkedin_profile_link

### quick_test_results.csv
- **Created by**: quick_test.py
- **Contains**: Test leads from single location
- **Format**: Same as above

### custom_event_planners.csv
- **Created by**: run_custom.py
- **Contains**: Custom search results
- **Format**: Same as above

### scraper.log
- **Created by**: All scripts
- **Contains**: Detailed execution logs
- **Use for**: Debugging, monitoring progress

## 🔍 Finding Information

### "How do I install?"
→ QUICKSTART.md or INSTALLATION.md

### "How do I run it?"
→ QUICKSTART.md or README.md

### "How do I customize cities/keywords?"
→ USAGE_GUIDE.md

### "What does each file do?"
→ This file (INDEX.md)

### "How does it work internally?"
→ PROJECT_SUMMARY.md

### "I'm getting errors"
→ INSTALLATION.md (troubleshooting) or scraper.log

### "What data will I get?"
→ README.md or example_output.csv

### "How do I modify the code?"
→ PROJECT_SUMMARY.md + source files

## 🛠️ Modification Guide

### To change search targets:
- **Edit**: config.py (SEARCH_KEYWORDS, US_MAJOR_CITIES)
- **Or edit**: main.py (selected_cities, selected_keywords)

### To adjust scraping behavior:
- **Edit**: config.py (REQUEST_DELAY, MAX_RETRIES, TIMEOUT)

### To add new data sources:
- **Edit**: scrapers.py (add new scraper class)
- **Update**: scrapers.py (run_all_scrapers function)

### To change validation rules:
- **Edit**: utils.py (validate_* functions)

### To modify output format:
- **Edit**: config.py (OUTPUT_FIELDS)
- **Edit**: main.py (save_to_csv function)

## 📦 Dependencies Reference

See requirements.txt for full list. Key dependencies:

| Package | Used In | Purpose |
|---------|---------|---------|
| beautifulsoup4 | utils.py, scrapers.py | HTML parsing |
| selenium | scrapers.py | Browser automation |
| requests | utils.py | HTTP requests |
| pandas | main.py, quick_test.py | Data manipulation |
| webdriver-manager | scrapers.py | Chrome driver |

## 🎓 Learning Path

### Beginner
1. QUICKSTART.md → Install → Run quick_test.py → Success!

### Intermediate
1. README.md → Understand features
2. USAGE_GUIDE.md → Customize config
3. Run main.py → Analyze results

### Advanced
1. PROJECT_SUMMARY.md → Understand architecture
2. Review scrapers.py → Learn implementations
3. Modify code → Add features
4. Test changes → Deploy

## 📞 Quick Reference

| Need | File | Command |
|------|------|---------|
| Install | INSTALLATION.md | `pip install -r requirements.txt` |
| Quick test | quick_test.py | `python3 quick_test.py` |
| Full run | main.py | `python3 main.py` |
| Custom | run_custom.py | `python3 run_custom.py` |
| Tests | test_scrapers.py | `python3 test_scrapers.py` |
| Config | config.py | Edit file |
| Help | README.md | Read file |

## ✅ Checklist for Success

- [ ] Read QUICKSTART.md
- [ ] Install dependencies
- [ ] Run quick test
- [ ] Review output CSV
- [ ] Read README.md
- [ ] Customize config (optional)
- [ ] Run main scraper
- [ ] Verify results
- [ ] Import to CRM
- [ ] Start outreach

---

**Need help? Start with QUICKSTART.md!**

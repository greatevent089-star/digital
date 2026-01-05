# Installation Guide

## Prerequisites

Before installing, ensure you have:

1. **Python 3.8 or higher**
   ```bash
   python3 --version
   ```
   If not installed, download from: https://www.python.org/downloads/

2. **pip (Python package manager)**
   ```bash
   pip3 --version
   ```
   Usually comes with Python. If missing, see: https://pip.pypa.io/en/stable/installation/

3. **Chrome or Chromium browser**
   - Required for Selenium web scraping
   - Download from: https://www.google.com/chrome/

4. **Internet connection**
   - Required for web scraping

## Installation Methods

### Method 1: Automated Setup (Recommended)

Run the setup script:

```bash
cd /home/engine/project
chmod +x setup.sh
./setup.sh
```

This will:
- Check Python version
- Create virtual environment (optional)
- Install all dependencies
- Verify Chrome installation
- Run a quick test (optional)

### Method 2: Manual Installation

#### Step 1: Navigate to project directory

```bash
cd /home/engine/project
```

#### Step 2: Create virtual environment (recommended)

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

#### Step 3: Install dependencies

```bash
pip3 install -r requirements.txt
```

This installs:
- beautifulsoup4 - HTML parsing
- selenium - Browser automation
- requests - HTTP requests
- pandas - Data manipulation
- lxml - XML/HTML parsing
- webdriver-manager - Chrome driver management
- python-dotenv - Environment variables
- fake-useragent - User agent rotation
- urllib3 - HTTP client
- certifi - SSL certificates

#### Step 4: Verify installation

```bash
python3 -c "import bs4, selenium, requests, pandas; print('✓ All packages installed')"
```

## Troubleshooting Installation

### Issue: pip command not found

**Solution:**
```bash
# Try pip3 instead
pip3 install -r requirements.txt

# Or use python3 -m pip
python3 -m pip install -r requirements.txt
```

### Issue: Permission denied

**Solution:**
```bash
# Install in user directory
pip3 install --user -r requirements.txt

# Or use sudo (not recommended)
sudo pip3 install -r requirements.txt
```

### Issue: Chrome driver errors

**Solution:**
```bash
# Update webdriver-manager
pip3 install --upgrade webdriver-manager

# Or manually install Chrome
# Ubuntu/Debian:
sudo apt-get update
sudo apt-get install chromium-browser

# macOS:
brew install --cask google-chrome

# Windows: Download from google.com/chrome
```

### Issue: SSL certificate errors

**Solution:**
```bash
pip3 install --upgrade certifi urllib3
```

### Issue: Selenium not working in headless mode

**Solution:**
Edit `scrapers.py` and temporarily remove the `--headless` option for debugging:
```python
# Comment out this line:
# chrome_options.add_argument('--headless')
```

## Verification

After installation, verify everything works:

### Test 1: Import check

```bash
python3 -c "import config; print('✓ Config OK')"
```

### Test 2: Quick test

```bash
python3 quick_test.py
```

Expected output:
- Progress messages
- Found X leads
- CSV file created

### Test 3: Run unit tests

```bash
python3 test_scrapers.py
```

Expected output:
- All tests pass
- No errors

## Post-Installation

### 1. Configure settings (optional)

Edit `config.py` to customize:
- Search keywords
- Target cities
- Request delays
- Output filename

### 2. Review documentation

- `README.md` - Complete documentation
- `USAGE_GUIDE.md` - Usage instructions
- `PROJECT_SUMMARY.md` - Project overview

### 3. Run your first scrape

```bash
# Quick test (single city)
python3 quick_test.py

# Full scrape (multiple cities)
python3 main.py

# Custom search
python3 run_custom.py
```

## Virtual Environment

### Why use virtual environment?

- Isolates project dependencies
- Prevents conflicts with other Python projects
- Easy to recreate environment
- Recommended for all Python projects

### Virtual environment commands

```bash
# Create
python3 -m venv venv

# Activate
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Deactivate
deactivate

# Delete
rm -rf venv  # Linux/Mac
rmdir /s venv  # Windows
```

## System Requirements

### Minimum Requirements
- Python 3.8+
- 2 GB RAM
- 500 MB disk space
- Internet connection

### Recommended Requirements
- Python 3.10+
- 4 GB RAM
- 1 GB disk space
- Fast internet connection

### Operating Systems
- ✓ Linux (Ubuntu, Debian, Fedora, etc.)
- ✓ macOS (10.14+)
- ✓ Windows (10, 11)
- ✓ WSL (Windows Subsystem for Linux)

## Dependencies Overview

### Core Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| beautifulsoup4 | 4.12.2 | HTML parsing |
| selenium | 4.15.2 | Browser automation |
| requests | 2.31.0 | HTTP requests |
| pandas | 2.1.3 | Data manipulation |
| lxml | 4.9.3 | Fast XML/HTML parsing |

### Supporting Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| webdriver-manager | 4.0.1 | Auto-manage Chrome driver |
| python-dotenv | 1.0.0 | Environment variables |
| fake-useragent | 1.4.0 | User agent rotation |
| urllib3 | 2.1.0 | HTTP client library |
| certifi | 2023.11.17 | SSL certificates |

## Updating

### Update all packages

```bash
pip3 install --upgrade -r requirements.txt
```

### Update specific package

```bash
pip3 install --upgrade selenium
```

### Check for outdated packages

```bash
pip3 list --outdated
```

## Uninstallation

### Remove virtual environment

```bash
rm -rf venv
```

### Uninstall packages

```bash
pip3 uninstall -r requirements.txt -y
```

### Remove project files

```bash
cd ..
rm -rf /home/engine/project
```

## Docker Installation (Alternative)

For advanced users, you can run in Docker:

```dockerfile
# Dockerfile (create this file)
FROM python:3.10-slim

RUN apt-get update && apt-get install -y \
    chromium \
    chromium-driver \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["python3", "main.py"]
```

```bash
# Build and run
docker build -t leadgen .
docker run -v $(pwd):/app leadgen
```

## Getting Help

If you encounter issues:

1. Check this installation guide
2. Review `scraper.log` for error details
3. Verify all prerequisites are met
4. Try in virtual environment
5. Check Python version compatibility
6. Ensure Chrome is installed
7. Test internet connection

## Next Steps

After successful installation:

1. ✓ Installation complete
2. → Read `README.md`
3. → Review `USAGE_GUIDE.md`
4. → Run `quick_test.py`
5. → Customize `config.py`
6. → Run `main.py`
7. → Review output CSV
8. → Import leads to CRM

## Success Checklist

- [ ] Python 3.8+ installed
- [ ] pip working correctly
- [ ] Virtual environment created (optional)
- [ ] Dependencies installed
- [ ] Chrome browser installed
- [ ] quick_test.py runs successfully
- [ ] CSV output file generated
- [ ] No errors in scraper.log

If all items are checked, you're ready to start generating leads! 🚀

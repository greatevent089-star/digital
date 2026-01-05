#!/usr/bin/env python3
import sys
import subprocess

def check_python_version():
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} (OK)")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} (Need 3.8+)")
        return False

def check_module(module_name, display_name=None):
    if display_name is None:
        display_name = module_name
    try:
        __import__(module_name)
        print(f"✓ {display_name}")
        return True
    except ImportError:
        print(f"✗ {display_name} (not installed)")
        return False

def check_chrome():
    try:
        result = subprocess.run(['which', 'google-chrome'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✓ Chrome browser")
            return True
        
        result = subprocess.run(['which', 'chromium-browser'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✓ Chromium browser")
            return True
        
        result = subprocess.run(['which', 'chromium'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✓ Chromium browser")
            return True
        
        print("⚠ Chrome/Chromium not found (may still work with Selenium)")
        return False
    except:
        print("⚠ Could not check for Chrome")
        return False

def main():
    print("\n" + "="*60)
    print("SETUP VERIFICATION")
    print("="*60 + "\n")
    
    results = []
    
    print("Checking Python...")
    results.append(check_python_version())
    
    print("\nChecking required packages...")
    results.append(check_module('bs4', 'beautifulsoup4'))
    results.append(check_module('selenium', 'selenium'))
    results.append(check_module('requests', 'requests'))
    results.append(check_module('pandas', 'pandas'))
    results.append(check_module('lxml', 'lxml'))
    results.append(check_module('webdriver_manager', 'webdriver-manager'))
    
    print("\nChecking browser...")
    check_chrome()
    
    print("\nChecking project files...")
    import os
    required_files = [
        'main.py',
        'scrapers.py',
        'utils.py',
        'config.py',
        'requirements.txt'
    ]
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file}")
            results.append(True)
        else:
            print(f"✗ {file} (missing)")
            results.append(False)
    
    print("\n" + "="*60)
    if all(results[:7]):
        print("✓ SETUP COMPLETE - Ready to run!")
        print("\nNext steps:")
        print("1. Run: python3 quick_test.py")
        print("2. Review: quick_test_results.csv")
        print("3. Run: python3 main.py")
    else:
        print("✗ SETUP INCOMPLETE")
        print("\nMissing dependencies. Install with:")
        print("  pip install -r requirements.txt")
        print("\nThen run this script again to verify.")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()

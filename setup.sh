#!/bin/bash

echo "=========================================="
echo "Event Planner Lead Generation Setup"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
if command -v python3 &>/dev/null; then
    PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
    echo "✓ Python 3 found: $PYTHON_VERSION"
else
    echo "✗ Python 3 not found. Please install Python 3.8 or higher."
    exit 1
fi

# Check if pip is installed
echo ""
echo "Checking pip..."
if command -v pip3 &>/dev/null; then
    echo "✓ pip3 found"
    PIP_CMD="pip3"
elif command -v pip &>/dev/null; then
    echo "✓ pip found"
    PIP_CMD="pip"
else
    echo "✗ pip not found. Please install pip."
    exit 1
fi

# Create virtual environment (optional but recommended)
echo ""
read -p "Create virtual environment? (recommended) [y/N]: " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    
    echo "Activating virtual environment..."
    source venv/bin/activate
    
    echo "✓ Virtual environment created and activated"
fi

# Install dependencies
echo ""
echo "Installing dependencies from requirements.txt..."
$PIP_CMD install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed successfully"
else
    echo "✗ Failed to install dependencies"
    exit 1
fi

# Check Chrome installation
echo ""
echo "Checking for Chrome/Chromium..."
if command -v google-chrome &>/dev/null || command -v chromium-browser &>/dev/null || command -v chromium &>/dev/null; then
    echo "✓ Chrome/Chromium found"
else
    echo "⚠ Chrome/Chromium not found"
    echo "  Selenium requires Chrome for web scraping"
    echo "  Please install Chrome or Chromium browser"
fi

# Create output directories
echo ""
echo "Creating directories..."
mkdir -p output
mkdir -p data
echo "✓ Directories created"

# Run test
echo ""
read -p "Run quick test to verify setup? [y/N]: " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo ""
    echo "Running quick test..."
    echo "This will take a few minutes..."
    python3 quick_test.py
fi

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Review quick_test_results.csv (if test was run)"
echo "2. Customize config.py if needed"
echo "3. Run: python3 main.py"
echo ""
echo "Documentation:"
echo "- README.md - Full documentation"
echo "- USAGE_GUIDE.md - Usage instructions"
echo "- PROJECT_SUMMARY.md - Project overview"
echo ""
echo "If you created a virtual environment, activate it with:"
echo "  source venv/bin/activate"
echo ""

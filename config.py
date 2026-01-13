import os

API_KEY = os.getenv('API_KEY', 'cf43dc3b598da185fcedea7d341ae2cb')

SEARCH_KEYWORDS = [
    'event planner',
    'event planning company',
    'wedding planner',
    'corporate event planner',
    'event coordinator',
    'party planner'
]

US_STATES = [
    'Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Colorado',
    'Connecticut', 'Delaware', 'Florida', 'Georgia', 'Hawaii', 'Idaho',
    'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky', 'Louisiana',
    'Maine', 'Maryland', 'Massachusetts', 'Michigan', 'Minnesota',
    'Mississippi', 'Missouri', 'Montana', 'Nebraska', 'Nevada',
    'New Hampshire', 'New Jersey', 'New Mexico', 'New York',
    'North Carolina', 'North Dakota', 'Ohio', 'Oklahoma', 'Oregon',
    'Pennsylvania', 'Rhode Island', 'South Carolina', 'South Dakota',
    'Tennessee', 'Texas', 'Utah', 'Vermont', 'Virginia', 'Washington',
    'West Virginia', 'Wisconsin', 'Wyoming'
]

US_MAJOR_CITIES = [
    'New York NY', 'Los Angeles CA', 'Chicago IL', 'Houston TX',
    'Phoenix AZ', 'Philadelphia PA', 'San Antonio TX', 'San Diego CA',
    'Dallas TX', 'San Jose CA', 'Austin TX', 'Jacksonville FL',
    'Fort Worth TX', 'Columbus OH', 'San Francisco CA', 'Charlotte NC',
    'Indianapolis IN', 'Seattle WA', 'Denver CO', 'Boston MA',
    'Nashville TN', 'Miami FL', 'Atlanta GA', 'Portland OR',
    'Las Vegas NV', 'Detroit MI', 'Minneapolis MN', 'Orlando FL',
    'Tampa FL', 'Raleigh NC'
]

REQUEST_DELAY = 2
MAX_RETRIES = 3
TIMEOUT = 15

USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15'
]

OUTPUT_FILE = 'event_planners_leads.csv'
OUTPUT_FIELDS = ['name', 'email', 'phone', 'location', 'linkedin_profile_link']

# -----------------------------------------------------------------------------
# Hotel scraping settings (used by hotel_main.py / hotel_scrapers.py)
# -----------------------------------------------------------------------------
HOTEL_REQUEST_DELAY = 3
HOTEL_TIMEOUT = 20
HOTEL_MAX_RETRIES = 3
HOTEL_MIN_DELAY = 2
HOTEL_MAX_DELAY = 5
HOTEL_DEFAULT_INPUT_FILE = 'hotel_urls.xlsx'
HOTEL_DEFAULT_OUTPUT_FILE = 'hotel_data.xlsx'

"""
Configuration settings for hotel scraping
"""

# Scraping delays and timeouts
HOTEL_REQUEST_DELAY = 3  # Delay between requests in seconds
HOTEL_TIMEOUT = 20  # Request timeout in seconds
HOTEL_MAX_RETRIES = 3  # Maximum retry attempts

# Rate limiting
MIN_DELAY = 2
MAX_DELAY = 5

# Excel settings
DEFAULT_INPUT_FILE = 'hotel_urls.xlsx'
DEFAULT_OUTPUT_FILE = 'hotel_data.xlsx'
INPUT_URL_COLUMN = 'URL'  # Default column name for URLs in input Excel

# Output Excel sheet names
SHEET_HOTEL_OVERVIEW = 'Hotel Overview'
SHEET_MEETING_ROOMS = 'Meeting Rooms'
SHEET_GUEST_ROOMS = 'Guest Rooms'

# Data fields for hotel overview
HOTEL_OVERVIEW_FIELDS = [
    'url',
    'hotel_name',
    'address',
    'city',
    'state',
    'zip_code',
    'phone',
    'email',
    'website',
    'star_rating',
    'total_rooms',
    'parking',
    'dining',
    'fitness_center',
    'pool',
    'spa',
    'business_center',
    'wifi',
    'airport_shuttle',
    'pet_friendly',
    'accessibility',
    'check_in_time',
    'check_out_time',
    'cancellation_policy',
    'amenities',
    'description',
    'scrape_status',
    'error_message'
]

# Data fields for meeting rooms
MEETING_ROOM_FIELDS = [
    'hotel_url',
    'hotel_name',
    'room_name',
    'room_type',
    'capacity_theater',
    'capacity_classroom',
    'capacity_banquet',
    'capacity_reception',
    'capacity_u_shape',
    'capacity_boardroom',
    'square_feet',
    'dimensions',
    'ceiling_height',
    'av_equipment',
    'wifi',
    'natural_light',
    'divisible',
    'catering_available',
    'amenities',
    'notes'
]

# Data fields for guest rooms
GUEST_ROOM_FIELDS = [
    'hotel_url',
    'hotel_name',
    'room_type',
    'room_name',
    'number_of_rooms',
    'square_feet',
    'bed_type',
    'bed_count',
    'max_occupancy',
    'view_type',
    'bathroom_type',
    'amenities',
    'description',
    'price_range'
]

# Selectors for common hotel website elements
# These are generic selectors that might work on many sites
COMMON_SELECTORS = {
    'hotel_name': [
        'h1.hotel-name',
        'h1.property-name',
        '.hotel-title',
        'h1[itemprop="name"]',
        'meta[property="og:title"]'
    ],
    'address': [
        '.address',
        '[itemprop="address"]',
        '.hotel-address',
        '.property-address'
    ],
    'phone': [
        'a[href^="tel:"]',
        '.phone',
        '[itemprop="telephone"]',
        '.contact-phone'
    ],
    'email': [
        'a[href^="mailto:"]',
        '.email',
        '[itemprop="email"]'
    ],
    'description': [
        '.hotel-description',
        '[itemprop="description"]',
        '.property-description',
        'meta[name="description"]'
    ],
    'amenities': [
        '.amenities',
        '.hotel-amenities',
        '.facilities',
        '[itemprop="amenityFeature"]'
    ],
    'meeting_rooms': [
        '.meeting-room',
        '.meeting-space',
        '.conference-room',
        '.event-space'
    ],
    'guest_rooms': [
        '.room-type',
        '.guest-room',
        '.accommodation',
        '.room-card'
    ]
}

# Keywords to identify meeting/event spaces
MEETING_ROOM_KEYWORDS = [
    'meeting', 'conference', 'ballroom', 'event', 'function',
    'boardroom', 'banquet', 'gathering', 'hall', 'space'
]

# Keywords to identify guest room types
GUEST_ROOM_KEYWORDS = [
    'room', 'suite', 'king', 'queen', 'double', 'deluxe',
    'standard', 'premium', 'executive', 'junior', 'presidential'
]

# Capacity type keywords
CAPACITY_KEYWORDS = {
    'theater': ['theater', 'theatre', 'auditorium'],
    'classroom': ['classroom', 'class'],
    'banquet': ['banquet', 'dinner', 'seated'],
    'reception': ['reception', 'standing', 'cocktail'],
    'u_shape': ['u-shape', 'u shape', 'hollow square'],
    'boardroom': ['boardroom', 'conference', 'board room']
}

# User agents for rotation
USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
]

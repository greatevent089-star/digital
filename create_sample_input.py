"""
Script to create sample hotel URLs Excel file for testing
"""
import pandas as pd

# Sample hotel URLs from various platforms and hotel chains
sample_urls = [
    'https://www.marriott.com/en-us/hotels/nymc-new-york-marriott-marquis/overview/',
    'https://www.hilton.com/en/hotels/laxcvhf-hilton-los-angeles-airport/',
    'https://www.hyatt.com/en-US/hotel/illinois/hyatt-regency-chicago/chirc',
    'https://www.ihg.com/holidayinn/hotels/us/en/san-francisco/sfocw/hoteldetail',
    'https://www.radissonhotels.com/en-us/hotels/radisson-hotel-orlando'
]

# Create DataFrame
df = pd.DataFrame({
    'Hotel URL': sample_urls,
    'Hotel Name': [''] * len(sample_urls),
    'Notes': [''] * len(sample_urls)
})

# Save to Excel
output_file = 'hotel_urls.xlsx'
df.to_excel(output_file, index=False)

print(f"Sample input file created: {output_file}")
print(f"Number of URLs: {len(sample_urls)}")
print("\nSample URLs:")
for idx, url in enumerate(sample_urls, 1):
    print(f"  {idx}. {url}")

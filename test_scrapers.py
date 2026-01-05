import unittest
from utils import (
    validate_email,
    validate_phone,
    validate_linkedin_url,
    normalize_phone,
    extract_emails_from_text,
    extract_phones_from_text,
    clean_text,
    deduplicate_leads
)


class TestUtils(unittest.TestCase):
    
    def test_validate_email(self):
        self.assertTrue(validate_email('john@example.org'))
        self.assertTrue(validate_email('contact@eventplanner.net'))
        self.assertFalse(validate_email('invalid@example.com'))
        self.assertFalse(validate_email('test@test.com'))
        self.assertFalse(validate_email('not-an-email'))
        self.assertFalse(validate_email('N/A'))
        self.assertFalse(validate_email(''))
    
    def test_validate_phone(self):
        self.assertTrue(validate_phone('(555) 123-4567'))
        self.assertTrue(validate_phone('555-123-4567'))
        self.assertTrue(validate_phone('5551234567'))
        self.assertFalse(validate_phone('123'))
        self.assertFalse(validate_phone('N/A'))
        self.assertFalse(validate_phone(''))
    
    def test_validate_linkedin_url(self):
        self.assertTrue(validate_linkedin_url('https://linkedin.com/in/johndoe'))
        self.assertTrue(validate_linkedin_url('https://www.linkedin.com/company/abc-events'))
        self.assertTrue(validate_linkedin_url('linkedin.com/in/janedoe'))
        self.assertFalse(validate_linkedin_url('https://facebook.com/johndoe'))
        self.assertFalse(validate_linkedin_url('N/A'))
        self.assertFalse(validate_linkedin_url(''))
    
    def test_normalize_phone(self):
        self.assertEqual(normalize_phone('5551234567'), '(555) 123-4567')
        self.assertEqual(normalize_phone('15551234567'), '+1 (555) 123-4567')
        self.assertEqual(normalize_phone('555-123-4567'), '(555) 123-4567')
    
    def test_extract_emails_from_text(self):
        text = "Contact us at john@events.com or info@planners.net for more info"
        emails = extract_emails_from_text(text)
        self.assertIn('john@events.com', emails)
        self.assertIn('info@planners.net', emails)
    
    def test_extract_phones_from_text(self):
        text = "Call us at (555) 123-4567 or 555-987-6543"
        phones = extract_phones_from_text(text)
        self.assertTrue(len(phones) >= 1)
    
    def test_clean_text(self):
        self.assertEqual(clean_text('  Multiple   spaces  '), 'Multiple spaces')
        self.assertEqual(clean_text(''), 'N/A')
        self.assertEqual(clean_text(None), 'N/A')
    
    def test_deduplicate_leads(self):
        leads = [
            {'name': 'John Doe', 'email': 'john@example.org', 'phone': '555-1234', 'location': 'NYC', 'linkedin_profile_link': 'N/A'},
            {'name': 'John Doe', 'email': 'john@example.org', 'phone': '555-1234', 'location': 'NYC', 'linkedin_profile_link': 'N/A'},
            {'name': 'Jane Smith', 'email': 'jane@example.org', 'phone': '555-5678', 'location': 'LA', 'linkedin_profile_link': 'N/A'}
        ]
        unique = deduplicate_leads(leads)
        self.assertEqual(len(unique), 2)


if __name__ == '__main__':
    unittest.main()

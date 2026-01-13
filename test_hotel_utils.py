import unittest

from bs4 import BeautifulSoup

import hotel_utils


class TestHotelUtils(unittest.TestCase):
    def test_extract_hotel_name_from_h1(self):
        html = """
        <html><head><title>Example Hotel | Official Site</title></head>
        <body><h1 class='hotel-name'>Example Hotel</h1></body></html>
        """
        soup = BeautifulSoup(html, 'lxml')
        self.assertEqual(hotel_utils.extract_hotel_name(soup), 'Example Hotel')

    def test_parse_meeting_room_table(self):
        html = """
        <html><body>
          <table>
            <tr><th>Room</th><th>Theater</th><th>Classroom</th><th>Sq Ft</th></tr>
            <tr><td>Ballroom</td><td>200</td><td>120</td><td>3,000</td></tr>
            <tr><td>Boardroom A</td><td>20</td><td>12</td><td>500</td></tr>
          </table>
        </body></html>
        """
        soup = BeautifulSoup(html, 'lxml')
        table = soup.find('table')
        rooms = hotel_utils.parse_meeting_room_table(table, 'https://example.com', 'Example Hotel')
        self.assertEqual(len(rooms), 2)
        self.assertEqual(rooms[0]['room_name'], 'Ballroom')
        self.assertEqual(rooms[0]['capacity_theater'], '200')
        self.assertEqual(rooms[0]['capacity_classroom'], '120')
        self.assertEqual(rooms[0]['square_feet'], '3000')

    def test_parse_guest_room_element(self):
        html = """
        <html><body>
          <div class='room-type'>
            <h3>Deluxe King Room</h3>
            <p>400 sq ft</p>
            <ul><li>Free WiFi</li><li>Mini fridge</li></ul>
          </div>
        </body></html>
        """
        soup = BeautifulSoup(html, 'lxml')
        el = soup.select_one('.room-type')
        room = hotel_utils.parse_guest_room_element(el, 'https://example.com', 'Example Hotel')
        self.assertIsNotNone(room)
        self.assertEqual(room['room_name'], 'Deluxe King Room')
        self.assertEqual(room['bed_type'], 'King')
        self.assertEqual(room['square_feet'], '400')
        self.assertIn('Free WiFi', room['amenities'])


if __name__ == '__main__':
    unittest.main()

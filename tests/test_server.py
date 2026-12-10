import unittest
from unittest.mock import patch
import server

class PredictHomePriceTestCase(unittest.TestCase):
    def setUp(self):
        server.app.config['TESTING'] = True
        self.app = server.app.test_client()

    @patch('util.get_estimated_price', return_value=120.5)
    def test_predict_home_price_valid(self, mock_get_estimated_price):
        response = self.app.post('/predict_home_price', data={
            'total_sqft': '1000',
            'location': 'Indiranagar',
            'bhk': '2',
            'bath': '2'
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {'estimated_price': 120.5})
        self.assertIn('Access-Control-Allow-Origin', response.headers)

    def test_predict_home_price_missing_fields(self):
        response = self.app.post('/predict_home_price', data={
            'total_sqft': '1000',
            'location': 'Indiranagar',
            'bhk': '2'
        })
        self.assertEqual(response.status_code, 400)
        self.assertIn('error', response.get_json())

    def test_predict_home_price_invalid_types(self):
        response = self.app.post('/predict_home_price', data={
            'total_sqft': 'invalid',
            'location': 'Indiranagar',
            'bhk': '2',
            'bath': '2'
        })
        self.assertEqual(response.status_code, 400)
        self.assertIn('error', response.get_json())

    def test_predict_home_price_invalid_ranges(self):
        response = self.app.post('/predict_home_price', data={
            'total_sqft': '-1000',
            'location': 'Indiranagar',
            'bhk': '2',
            'bath': '2'
        })
        self.assertEqual(response.status_code, 400)
        self.assertIn('error', response.get_json())

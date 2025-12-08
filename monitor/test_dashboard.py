import unittest
from dashboard import app

class TestDashboard(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
    
    def test_dashboard_accessible(self):
        """Happy path: Dashboard responds"""
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_api_containers(self):
        """API returns container list"""
        response = self.app.get('/api/containers')
        self.assertEqual(response.status_code, 200)
        self.assertIn('application/json', response.content_type)
    
    def test_api_alerts(self):
        """API returns alerts"""
        response = self.app.get('/api/alerts')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIsInstance(data, list)
    
    def test_api_metrics(self):
        """API returns metrics"""
        response = self.app.get('/api/metrics')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn('timestamp', data)
        self.assertIn('containers_monitored', data)
    
    def test_negative_invalid_endpoint(self):
        """Negative test: Invalid endpoint returns 404"""
        response = self.app.get('/api/invalid')
        self.assertEqual(response.status_code, 404)
    
    def test_negative_bad_method(self):
        """Negative test: POST to GET endpoint returns 405"""
        response = self.app.post('/api/containers')
        self.assertEqual(response.status_code, 405)

if __name__ == '__main__':
    unittest.main()
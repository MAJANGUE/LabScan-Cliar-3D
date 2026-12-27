import unittest
from app import app

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
    def test_home(self):
        self.assertEqual(self.client.get('/').status_code, 200)
    def test_health(self):
        self.assertEqual(self.client.get('/api/health').json['status'], 'ok')
    def test_taxa(self):
        data = self.client.get('/api/taxa').json
        self.assertEqual(len(data['taxa']), 12)
        self.assertEqual(len(data['references']), 4)

if __name__ == '__main__':
    unittest.main()

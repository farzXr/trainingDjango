from django.test import TestCase

class TestMocTests(TestCase):
    def test_1(self):
        response = self.client.get('/test/1')
        self.assertEqual(response.status_code, 200 )

    def test_2(self):
        response = self.client.get('/test/2')
        self.assertIn('UFO', response.content.decode())
from django.test import TestCase
from rest_framework.test import APIClient
from .models import Dealer

class DealershipApiTests(TestCase):
    def setUp(self):
        self.dealer = Dealer.objects.create(name="Test Motors", city="Wichita", state="Kansas", address="1 Main St")
        self.client = APIClient()
    def test_dealer_list(self):
        response = self.client.get("/api/dealers/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
    def test_state_filter(self):
        response = self.client.get("/api/dealers/?state=Kansas")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
    def test_sentiment(self):
        response = self.client.post("/api/analyze-review/", {"review": "Fantastic services"}, format="json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["sentiment"], "positive")

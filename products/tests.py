from django.contrib.auth.models import User
from django.core.management import call_command
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Product


class ProductAPITests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_products", verbosity=0)
        cls.user = User.objects.create_user("tester", password="pass12345")

    def test_seed_has_at_least_20_products(self):
        self.assertGreaterEqual(Product.objects.count(), 20)

    def test_list_is_public_and_paginated(self):
        res = self.client.get("/api/products/")
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(res.data["count"], 20)
        self.assertEqual(len(res.data["results"]), 10)

    def test_retrieve_one(self):
        pk = Product.objects.first().pk
        res = self.client.get(f"/api/products/{pk}/")
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertIn("category_name", res.data)

    def test_search(self):
        res = self.client.get("/api/products/?search=keyboard")
        self.assertEqual(res.data["count"], 1)

    def test_price_filter_and_ordering(self):
        res = self.client.get("/api/products/?max_price=1000&ordering=-price")
        prices = [float(p["price"]) for p in res.data["results"]]
        self.assertTrue(all(p <= 1000 for p in prices))
        self.assertEqual(prices, sorted(prices, reverse=True))

    def test_category_slug_filter(self):
        res = self.client.get("/api/products/?category_slug=books")
        self.assertEqual(res.data["count"], 3)

    def test_anonymous_cannot_create(self):
        res = self.client.post("/api/products/", {"name": "X", "price": "1", "category": 1})
        self.assertIn(res.status_code, (401, 403))

    def test_authenticated_can_create_and_validation_works(self):
        self.client.force_authenticate(self.user)
        category_id = Product.objects.first().category_id
        ok = self.client.post(
            "/api/products/",
            {"name": "New Item", "price": "99.50", "stock": 3, "category": category_id},
        )
        self.assertEqual(ok.status_code, status.HTTP_201_CREATED)
        bad = self.client.post(
            "/api/products/",
            {"name": "Bad Item", "price": "-5", "category": category_id},
        )
        self.assertEqual(bad.status_code, status.HTTP_400_BAD_REQUEST)

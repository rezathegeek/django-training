from django.test import TestCase
from django.urls import reverse
from apps.categories.models import Category
from .models import Product


class ProductModelTest(TestCase):
    """Unit tests for the Product model."""

    def setUp(self):
        self.category = Category.objects.create(name="Electronics", slug="electronics")
        self.product = Product.objects.create(
            category=self.category,
            name="Test Phone",
            price="299.99",
            stock=10,
        )

    def test_slug_auto_generated(self):
        """slug should be generated from name if not provided."""
        self.assertEqual(self.product.slug, "test-phone")

    def test_str_returns_name(self):
        """__str__ should return the product name."""
        self.assertEqual(str(self.product), "Test Phone")

    def test_product_is_active_by_default(self):
        """New products should be active by default."""
        self.assertTrue(self.product.is_active)

    def test_stock_defaults_to_zero(self):
        """A product created without stock should default to 0."""
        product = Product.objects.create(
            category=self.category,
            name="No Stock Item",
            slug="no-stock-item",
            price="9.99",
        )
        self.assertEqual(product.stock, 0)


class ProductListAPITest(TestCase):
    """Integration tests for the product list API endpoint."""

    def setUp(self):
        self.category = Category.objects.create(name="Books", slug="books")
        Product.objects.create(
            category=self.category, name="Django Book", slug="django-book",
            price="49.99", stock=5, is_active=True
        )
        Product.objects.create(
            category=self.category, name="Hidden Book", slug="hidden-book",
            price="19.99", stock=3, is_active=False
        )

    def test_product_list_returns_200(self):
        """GET /api/products/ should return 200 OK."""
        url = reverse("products:product-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_only_active_products_returned(self):
        """Inactive products should not appear in the list."""
        url = reverse("products:product-list")
        response = self.client.get(url)
        data = response.json()
        self.assertEqual(data["count"], 1)
        self.assertEqual(data["results"][0]["name"], "Django Book")

    def test_search_filter_works(self):
        """?search= should filter products by name."""
        url = reverse("products:product-list") + "?search=django"
        response = self.client.get(url)
        data = response.json()
        self.assertEqual(data["count"], 1)

    def test_category_filter_works(self):
        """?category= should filter products by category slug."""
        url = reverse("products:product-list") + "?category=books"
        response = self.client.get(url)
        data = response.json()
        self.assertEqual(data["count"], 1)

    def test_product_detail_returns_200(self):
        """GET /api/products/<slug>/ should return 200 for an existing product."""
        url = reverse("products:product-detail", kwargs={"slug": "django-book"})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_product_detail_404_for_missing(self):
        """GET /api/products/<slug>/ should return 404 for a missing product."""
        url = reverse("products:product-detail", kwargs={"slug": "nonexistent"})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_post_method_not_allowed(self):
        """Only GET should be allowed on the product list endpoint."""
        url = reverse("products:product-list")
        response = self.client.post(url, {})
        self.assertEqual(response.status_code, 405)


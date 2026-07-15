from django.test import TestCase
from django.urls import reverse
from .models import Category


class CategoryModelTest(TestCase):
    """Unit tests for the Category model."""

    def test_slug_auto_generated(self):
        """slug should be auto-generated from name when not provided."""
        cat = Category.objects.create(name="Home Appliances")
        self.assertEqual(cat.slug, "home-appliances")

    def test_str_returns_name(self):
        """__str__ should return the category name."""
        cat = Category.objects.create(name="Sports", slug="sports")
        self.assertEqual(str(cat), "Sports")

    def test_is_active_by_default(self):
        """New categories should be active by default."""
        cat = Category.objects.create(name="Garden", slug="garden")
        self.assertTrue(cat.is_active)

    def test_parent_child_relationship(self):
        """A category can have a parent (subcategory support)."""
        parent = Category.objects.create(name="Electronics", slug="electronics")
        child = Category.objects.create(
            name="Phones", slug="phones", parent=parent
        )
        self.assertEqual(child.parent, parent)
        self.assertIn(child, parent.children.all())


class CategoryListAPITest(TestCase):
    """Integration tests for the category list API endpoint."""

    def setUp(self):
        self.parent = Category.objects.create(name="Electronics", slug="electronics")
        self.child = Category.objects.create(
            name="Phones", slug="phones", parent=self.parent
        )
        self.inactive = Category.objects.create(
            name="Hidden", slug="hidden", is_active=False
        )

    def test_category_list_returns_200(self):
        """GET /api/categories/ should return 200 OK."""
        url = reverse("categories:category-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_only_top_level_categories_returned(self):
        """Only root (parent=None) active categories are listed."""
        url = reverse("categories:category-list")
        response = self.client.get(url)
        data = response.json()
        # Only 'Electronics' is top-level and active
        self.assertEqual(data["count"], 1)

    def test_children_nested_in_parent(self):
        """Children should appear nested inside their parent."""
        url = reverse("categories:category-list")
        data = self.client.get(url).json()
        self.assertEqual(len(data["results"][0]["children"]), 1)
        self.assertEqual(data["results"][0]["children"][0]["slug"], "phones")

    def test_category_detail_returns_200(self):
        """GET /api/categories/<slug>/ should return 200."""
        url = reverse("categories:category-detail", kwargs={"slug": "electronics"})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_category_detail_404_for_missing(self):
        """GET /api/categories/<slug>/ should 404 for missing category."""
        url = reverse("categories:category-detail", kwargs={"slug": "not-here"})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)


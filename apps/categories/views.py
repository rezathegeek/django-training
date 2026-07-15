from django.http import JsonResponse
from django.views.decorators.http import require_GET

from .models import Category


def _serialize_category(category, include_children=False):
    """Convert a Category instance to a JSON-serializable dictionary."""
    data = {
        "id": category.id,
        "name": category.name,
        "slug": category.slug,
        "parent": category.parent.name if category.parent else None,
        "is_active": category.is_active,
    }
    if include_children:
        data["children"] = [
            {"id": c.id, "name": c.name, "slug": c.slug}
            for c in category.children.filter(is_active=True)
        ]
    return data


@require_GET
def category_list(request):
    """
    GET /api/categories/
    Returns a flat list of all active top-level categories with their children.
    """
    categories = Category.objects.filter(
        is_active=True, parent__isnull=True
    ).prefetch_related("children")

    data = [_serialize_category(c, include_children=True) for c in categories]
    return JsonResponse({"count": len(data), "results": data})


@require_GET
def category_detail(request, slug):
    """
    GET /api/categories/<slug>/
    Returns a category and its associated active products.
    """
    try:
        category = Category.objects.prefetch_related(
            "children", "products"
        ).get(slug=slug, is_active=True)
    except Category.DoesNotExist:
        return JsonResponse({"error": "Category not found."}, status=404)

    products = category.products.filter(is_active=True).select_related("category")
    product_data = [
        {
            "id": p.id,
            "name": p.name,
            "slug": p.slug,
            "price": str(p.price),
            "stock": p.stock,
            "image": p.image.url if p.image else None,
        }
        for p in products
    ]

    data = _serialize_category(category, include_children=True)
    data["products"] = product_data
    return JsonResponse(data)


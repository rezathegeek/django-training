from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.db.models import Q

from .models import Product


def _serialize_product(product):
    """Convert a Product instance to a JSON-serializable dictionary."""
    return {
        "id": product.id,
        "name": product.name,
        "slug": product.slug,
        "description": product.description,
        "price": str(product.price),  # Decimal → string to avoid float issues
        "stock": product.stock,
        "is_active": product.is_active,
        "category": {
            "id": product.category.id,
            "name": product.category.name,
            "slug": product.category.slug,
        },
        "image": product.image.url if product.image else None,
        "created_at": product.created_at.isoformat(),
    }


@require_GET
def product_list(request):
    """
    GET /api/products/
    Returns a list of all active products.

    Optional query params:
      - ?search=<term>     → filter by name or description
      - ?category=<slug>   → filter by category slug
    """
    queryset = Product.objects.select_related("category").filter(is_active=True)

    # Search filter
    search = request.GET.get("search", "").strip()
    if search:
        queryset = queryset.filter(
            Q(name__icontains=search) | Q(description__icontains=search)
        )

    # Category filter
    category = request.GET.get("category", "").strip()
    if category:
        queryset = queryset.filter(category__slug=category)

    data = [_serialize_product(p) for p in queryset]
    return JsonResponse({"count": len(data), "results": data})


@require_GET
def product_detail(request, slug):
    """
    GET /api/products/<slug>/
    Returns details for a single product.
    """
    try:
        product = Product.objects.select_related("category").get(
            slug=slug, is_active=True
        )
    except Product.DoesNotExist:
        return JsonResponse({"error": "Product not found."}, status=404)

    return JsonResponse(_serialize_product(product))

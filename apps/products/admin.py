from django.contrib import admin
from django.utils.html import format_html
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = ["name", "category", "price", "stock", "is_active", "image_preview", "created_at"]
    search_fields = ["name", "slug", "description"]
    list_filter = ["category", "is_active"]
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ["image_preview", "created_at", "updated_at"]

    fieldsets = (
        ("Basic Info", {
            "fields": ("name", "slug", "category", "description")
        }),
        ("Pricing & Stock", {
            "fields": ("price", "stock", "is_active")
        }),
        ("Media", {
            "fields": ("image", "image_preview")
        }),
        ("Timestamps", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",)
        }),
    )

    @admin.display(description="Image")
    def image_preview(self, obj):
        """Render a small thumbnail of the product image in the admin."""
        if obj.image:
            return format_html(
                '<img src="{}" style="height:60px; border-radius:4px;" />',
                obj.image.url
            )
        return "—"
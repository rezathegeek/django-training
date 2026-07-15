from django.contrib import admin
from .models import Category


class SubCategoryInline(admin.TabularInline):
    """Show direct subcategories inline within a parent category."""
    model = Category
    extra = 0
    fields = ("name", "slug", "is_active")
    prepopulated_fields = {"slug": ("name",)}
    verbose_name = "Subcategory"
    verbose_name_plural = "Subcategories"
    fk_name = "parent"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = ["name", "slug", "parent", "is_active", "created_at"]
    search_fields = ["name", "slug"]
    list_filter = ["is_active", "parent"]
    prepopulated_fields = {"slug": ("name",)}
    inlines = [SubCategoryInline]
    readonly_fields = ["created_at", "updated_at"]
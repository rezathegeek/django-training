from django.db import models
from django.utils.text import slugify
from django.core.validators import MinValueValidator




class Product(models.Model):

    category = models.ForeignKey(
        "categories.Category",
        on_delete=models.PROTECT,
        related_name="products"
    )


    name = models.CharField(
        max_length=200
    )


    slug = models.SlugField(
        max_length=220,
        unique=True
    )


    description = models.TextField(
        blank=True,
        help_text="Detailed description of the product."
    )


    image = models.ImageField(
        upload_to="products/",
        blank=True,
        null=True,
        help_text="Main product image."
    )


    price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[
            MinValueValidator(0)
        ],
        help_text="Product price in the default currency."
    )


    stock = models.PositiveIntegerField(
        default=0,
        help_text="Number of units currently available in stock."
    )


    is_active = models.BooleanField(
        default=True
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    updated_at = models.DateTimeField(
        auto_now=True
    )


    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Product"
        verbose_name_plural = "Products"


    def __str__(self):
        return self.name


    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)

        super().save(*args, **kwargs)
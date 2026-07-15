from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """
    Extended profile for the built-in Django User model.
    Linked with a OneToOneField so every User can have exactly one profile.
    """

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    phone = models.CharField(
        max_length=20,
        blank=True,
        help_text="Contact phone number."
    )

    address = models.TextField(
        blank=True,
        help_text="Shipping/billing address."
    )

    avatar = models.ImageField(
        upload_to="avatars/",
        blank=True,
        null=True,
        help_text="Profile picture."
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"

    def __str__(self):
        return f"Profile of {self.user.username}"


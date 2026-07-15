from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User

from .models import UserProfile


class UserProfileInline(admin.StackedInline):
    """Display UserProfile fields inline within the User admin page."""
    model = UserProfile
    can_delete = False
    verbose_name_plural = "Profile"
    fields = ("phone", "address", "avatar")


class UserAdmin(BaseUserAdmin):
    """Extended User admin that shows the profile inline."""
    inlines = (UserProfileInline,)


# Re-register User with our custom admin
admin.site.unregister(User)
admin.site.register(User, UserAdmin)


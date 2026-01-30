# admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User
from django.utils.translation import gettext_lazy as _

class UserAdmin(BaseUserAdmin):
    model = User
    list_display = ("email", "first_name", "last_name", "account_type", "is_staff", "is_superuser")
    list_filter = ("is_staff", "is_superuser", "is_active")
    ordering = ("email",)
    search_fields = ("email", "username")
    
    fieldsets = (
        (None, {"fields": ("email", "first_name", "last_name", "account_type", "password")}),
        (_("Personal info"), {"fields": ("phone_number", "address", "city", "state", "pincode", "country")}),
        (_("Permissions"), {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        (_("Important dates"), {"fields": ("last_login", "date_joined")}),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "first_name", "last_name", "account_type", "password1", "password2"),
        }),
    )

admin.site.register(User, UserAdmin)
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class UtilisateurAdmin(UserAdmin):
    # Ajoute le champ « rôle » aux formulaires de création et de modification.
    fieldsets = UserAdmin.fieldsets + (("Rôle", {"fields": ("role",)}),)
    add_fieldsets = UserAdmin.add_fieldsets + (("Rôle", {"fields": ("role",)}),)
    list_display = ("username", "role", "is_active", "is_staff")
    list_filter = ("role", "is_active")
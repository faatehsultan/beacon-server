from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'email', 'is_staff', 'is_officer', 'campus']
    fieldsets = UserAdmin.fieldsets + (
        ('Beacon Info', {'fields': ('phone_number', 'is_officer', 'campus', 'avatar')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)

from django.contrib import admin

from .models import DisplayPreferences


@admin.register(DisplayPreferences)
class DisplayPreferencesAdmin(admin.ModelAdmin):
    list_display = ("user", "large_text", "high_contrast", "updated_at")

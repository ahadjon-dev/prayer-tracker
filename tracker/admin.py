from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from tracker.models import User, Prayer, Backlog


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    prayer_settings = (
        "Prayer settings",
        {"fields": ("country", "city", "method", "school", "timezone", "tracking_start")},
    )
    fieldsets = BaseUserAdmin.fieldsets + (prayer_settings,)
    add_fieldsets = BaseUserAdmin.add_fieldsets + (prayer_settings,)
    list_display = ("first_name", "last_name", "username", "timezone")
    list_filter = ("username",)
    search_fields = ("username",)


@admin.register(Prayer)
class PrayerAdmin(admin.ModelAdmin):
    list_display = ("user", "date", "name", "starts_at", "ends_at", "prayed_time")
    list_filter = ("user", "name")
    search_fields = ("user__username", "name")


@admin.register(Backlog)
class BacklogAdmin(admin.ModelAdmin):
    list_display = ("user", "name", "count")
    list_filter = ("user", "name", "count")
    search_fields = ("user__username", "name", "count")

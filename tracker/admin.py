from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from tracker.models import User, Prayer, Backlog


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ("first_name", "last_name", "username", "timezone")
    list_filter = ("username",)
    search_fields = ("username",)


@admin.register(Prayer)
class PrayerAdmin(admin.ModelAdmin):
    list_display = ("user", "name")
    list_filter = ("user", "name")
    search_fields = ("user", "name")


@admin.register(Backlog)
class BacklogAdmin(admin.ModelAdmin):
    list_display = ("user", "name", "count")
    list_filter = ("user", "name", "count")
    search_fields = ("user", "name", "count")
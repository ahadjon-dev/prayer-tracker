from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


class User(AbstractUser):

    class School(models.TextChoices):
        HANAFI = "HANAFI", "hanafi"
        SHAFI = "SHAFI", "shafi"
        MALIKI = "MALIKI", "maliki"
        HANBALI = "HANBALI", "hanbali"

    country = models.CharField(max_length=120)
    city = models.CharField(max_length=120)
    # Existing accounts have no recorded calculation method. Require it on forms.
    method = models.PositiveSmallIntegerField(null=True, verbose_name="calculation method")
    school = models.CharField(max_length=10, choices=School, default=School.HANAFI)
    tracking_start = models.DateField(default=timezone.localdate)
    timezone = models.CharField(max_length=64)


class Prayer(models.Model):

    class PrayerNames(models.TextChoices):
        FAJR = "FAJR", "fajr"
        ZUHR = "ZUHR", "zuhr"
        ASR = "ASR", "asr"
        MAGHRIB = "MAGHRIB", "Mag'rib"
        ISHA = "ISHA", 'isha'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='prayers')
    date = models.DateField()
    name = models.CharField(max_length=10, choices=PrayerNames)
    prayed_time = models.DateTimeField(null=True, blank=True)
    note = models.CharField(max_length=255, blank=True)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()

    class Meta:
        ordering = ["date", "starts_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "date", "name"],
                name="unique_prayer_user",
                violation_error_message="This prayer already exists."
            ),
            models.CheckConstraint(
                condition=models.Q(ends_at__gt=models.F("starts_at")),
                name="prayer_end_after_start",
            ),
            models.CheckConstraint(
                condition=models.Q(prayed_time__isnull=True)
                | models.Q(prayed_time__gte=models.F("starts_at")),
                name="prayer_time_after_start",
            ),
        ]


class Backlog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='backlog')
    name = models.CharField(max_length=10, choices=Prayer.PrayerNames)
    count = models.PositiveIntegerField(default=0)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "name"],
                name="unique_backlog_prayer",
                violation_error_message="This prayer already exists."
            )
        ]

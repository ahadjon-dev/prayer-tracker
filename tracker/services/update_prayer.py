from tracker.models import Prayer, User
from rest_framework.validators import ValidationError
from django.shortcuts import get_object_or_404


def update_prayer(pk, data):
    user_id = data["user"]["user_id"]
    user = User.objects.filter(id=user_id).first()
    if not user:
        raise ValidationError(f"User with id {user_id} does not exist")
    prayer = get_object_or_404(Prayer, pk=pk, user=user)
    prayer.name = data.get("name", prayer.name)
    prayer.date = data.get("date", prayer.date)
    prayer.prayed_time = data.get("prayed_time", prayer.prayed_time)
    prayer.note = data.get("note", prayer.note)
    prayer.starts_at = data.get("starts_at", prayer.starts_at)
    prayer.ends_at = data.get("ends_at", prayer.ends_at)
    prayer.full_clean()
    prayer.save()
    return prayer


from tracker.models import Prayer, User
from rest_framework.validators import ValidationError


def update_prayer(data):
    user_id = data["user"]["user_id"]
    user = User.objects.filter(id=user_id).first()
    if not user:
        raise ValidationError(f"User with id {user_id} does not exist")
    prayer = Prayer.objects.update(
        user = user,
        name = data["name"],
        date = data["date"],
        prayed_time = data["prayed_time"],
        note = data["note"],
        starts_at = data["starts_at"],
        ends_at = data["ends_at"]
    )
    return prayer
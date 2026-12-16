from tracker.models import Prayer


def list_prayers():
    return Prayer.objects.select_related("user").order_by("-date")
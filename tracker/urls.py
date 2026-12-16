from django.urls import path
from tracker.views.list_prayers import PrayerListView
from tracker.views.create_prayer import PrayerCreateView


urlpatterns = [
    path('prayers/', PrayerListView.as_view(), name="prayer-list"),
    path('prayers/create', PrayerCreateView.as_view(), name="create-prayer"),

]

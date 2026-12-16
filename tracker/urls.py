from django.urls import path
from tracker.views.list_prayers import PrayerListView
from tracker.views.create_prayer import PrayerCreateView
from tracker.views.update_prayer import PrayerUpdateView


urlpatterns = [
    path('prayers/', PrayerListView.as_view(), name="prayer-list"),
    path('prayers/create/', PrayerCreateView.as_view(), name="create-prayer"),
    path('prayers/<int:pk>/update/', PrayerUpdateView.as_view(), name="update-prayer"),

]

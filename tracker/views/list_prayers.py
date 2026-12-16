from django.shortcuts import render
from rest_framework import serializers
from tracker.models import Prayer
from rest_framework.views import APIView
from rest_framework.pagination import PageNumberPagination
from tracker.services.list_prayers import list_prayers


class PrayerListSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    user = serializers.CharField()
    name = serializers.CharField()
    prayed_time = serializers.DateTimeField()
    note = serializers.CharField()
    starts_at = serializers.DateTimeField()
    ends_at = serializers.DateTimeField()


class PrayerListView(APIView):
    pagination_class = PageNumberPagination
    
    def get(self, request):
        queryset = list_prayers()
        paginator = self.pagination_class()
        paginator.page_size = 50
        paginated_queryset = paginator.paginate_queryset(queryset, request, view=self)
        serializer = PrayerListSerializer(paginated_queryset, many=True)
        return paginator.get_paginated_response(serializer.data)


from django.shortcuts import render
from rest_framework import serializers, status
from tracker.models import Prayer
from rest_framework.views import APIView
from rest_framework.pagination import PageNumberPagination
from tracker.services.create_prayer import create_prayer
from rest_framework.response import Response


class CreatePrayerSerializer(serializers.Serializer):

    class CreatePrayerUserSerializer(serializers.Serializer):
        user_id = serializers.IntegerField()
    
    user = CreatePrayerUserSerializer()
    name = serializers.CharField()
    prayed_time = serializers.DateTimeField()
    note = serializers.CharField()
    date = serializers.DateField()
    starts_at = serializers.DateTimeField()
    ends_at = serializers.DateTimeField()


class PrayerCreateView(APIView):
    
    def post(self, request):
        serializer = CreatePrayerSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        prayer = create_prayer(serializer.validated_data)
        return Response({"prayer_id": prayer.id}, status=status.HTTP_201_CREATED)

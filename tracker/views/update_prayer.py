from rest_framework import serializers, status
from rest_framework.views import APIView
from rest_framework.response import Response
from tracker.services.update_prayer import update_prayer


class UpdatePrayerSerializer(serializers.Serializer):

    class UpdatePrayerUserSerializer(serializers.Serializer):
        user_id = serializers.IntegerField()
    
    user = UpdatePrayerUserSerializer()
    name = serializers.CharField()
    prayed_time = serializers.DateTimeField()
    note = serializers.CharField()
    date = serializers.DateField()
    starts_at = serializers.DateTimeField()
    ends_at = serializers.DateTimeField()


class PrayerUpdateView(APIView):
    
    def put(self, request, pk):
        serializer = UpdatePrayerSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        prayer = update_prayer(pk, serializer.validated_data)
        return Response({"prayer_id": prayer.id}, status=status.HTTP_201_CREATED)

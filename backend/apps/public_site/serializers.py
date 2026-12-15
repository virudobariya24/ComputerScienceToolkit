from rest_framework import serializers

from .models import PublicAnnouncement


class PublicAnnouncementSerializer(serializers.ModelSerializer):
    class Meta:
        model = PublicAnnouncement
        fields = ['id', 'title', 'slug', 'summary', 'status', 'created_at']

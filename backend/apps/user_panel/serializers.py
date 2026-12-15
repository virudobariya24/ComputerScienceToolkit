from rest_framework import serializers

from .models import UserEnrollment


class UserEnrollmentSerializer(serializers.ModelSerializer):
    course_title = serializers.CharField(source='course.title', read_only=True)
    course_slug = serializers.CharField(source='course.slug', read_only=True)

    class Meta:
        model = UserEnrollment
        fields = ['id', 'course', 'course_title', 'course_slug', 'progress_percent', 'updated_at']
        read_only_fields = ['id', 'course_title', 'course_slug', 'updated_at']

"""Template and API views for the Public Website."""
from django.shortcuts import render
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView

from apps.core.contracts import PublishStatus, success_response

from .models import PublicAnnouncement
from .serializers import PublicAnnouncementSerializer


def home_view(request):
    """Public Website landing page."""
    track_headers = ['Track', 'Level', 'Modules']
    track_rows = [
        ['Data Structures & Algorithms', 'Core', 12],
        ['Operating Systems', 'Intermediate', 8],
        ['Database Management Systems', 'Core', 10],
    ]
    return render(
        request,
        'public_site/home.html',
        {
            'page_title': 'Computer Science ToolKit',
            'track_headers': track_headers,
            'track_rows': track_rows,
        },
    )


def login_view(request):
    """Public login page wired to JWT auth helper."""
    return render(
        request,
        'public_site/login.html',
        {'page_title': 'Sign In'},
    )


class PublicOverviewAPIView(APIView):
    """Publicly accessible overview endpoint using shared core contracts."""
    permission_classes = [AllowAny]

    def get(self, request):
        announcements = PublicAnnouncement.objects.filter(
            status=PublishStatus.PUBLISHED
        )[:5]
        serializer = PublicAnnouncementSerializer(announcements, many=True)
        return success_response(
            data={
                'site_name': 'Computer Science ToolKit',
                'announcements': serializer.data,
            },
            message='Public overview loaded',
        )

"""Template and admin-only API views for Web Admin."""
from django.contrib.auth import get_user_model
from django.shortcuts import render
from rest_framework.permissions import IsAdminUser
from rest_framework.views import APIView

from apps.core.contracts import success_response
from apps.curriculum.models import Course
from apps.public_site.models import PublicAnnouncement

User = get_user_model()


def web_admin_dashboard_view(request):
    """Web Admin dashboard template (reuses common UI + JWT/API helpers)."""
    return render(
        request,
        'web_admin/dashboard.html',
        {'page_title': 'Web Admin'},
    )


class WebAdminSummaryAPIView(APIView):
    """Admin-only summary across Public Website, Curriculum, and Accounts."""
    permission_classes = [IsAdminUser]

    def get(self, request):
        courses = list(
            Course.objects.values('id', 'title', 'slug', 'status')[:20]
        )
        return success_response(
            data={
                'counts': {
                    'users': User.objects.count(),
                    'courses': Course.objects.count(),
                    'announcements': PublicAnnouncement.objects.count(),
                },
                'courses': courses,
            },
            message='Web Admin summary loaded',
        )

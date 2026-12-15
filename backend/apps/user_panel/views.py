"""Template and authenticated API views for the User Panel."""
from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from apps.core.contracts import success_response

from .models import UserEnrollment
from .serializers import UserEnrollmentSerializer


def panel_dashboard_view(request):
    """User Panel dashboard template (protected on client via JWT helper)."""
    return render(
        request,
        'user_panel/dashboard.html',
        {'page_title': 'User Panel'},
    )


class UserPanelProfileAPIView(APIView):
    """Authenticated user profile + enrollments summary for User Panel."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        enrollments = UserEnrollment.objects.filter(user=request.user).select_related('course')
        serializer = UserEnrollmentSerializer(enrollments, many=True)
        return success_response(
            data={
                'username': request.user.username,
                'email': request.user.email,
                'is_staff': request.user.is_staff,
                'enrollments': serializer.data,
            },
            message='User panel data loaded',
        )

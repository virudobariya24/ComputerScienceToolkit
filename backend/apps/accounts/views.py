"""Account API views reusing shared core contracts."""
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from apps.core.contracts import success_response

from .models import UserProfile
from .serializers import UserAccountSerializer, UserProfileSerializer


class AccountMeAPIView(APIView):
    """Return or update the authenticated user's account profile."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        UserProfile.objects.get_or_create(user=request.user)
        serializer = UserAccountSerializer(request.user)
        return success_response(data=serializer.data, message='Account loaded')

    def patch(self, request):
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        serializer = UserProfileSerializer(profile, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return success_response(data=serializer.data, message='Profile updated')

"""Template and API views for Curriculum."""
from django.shortcuts import render
from rest_framework import generics

from apps.core.contracts import PublishStatus
from apps.core.permissions import IsAdminOrReadOnly

from .models import Course
from .serializers import CourseSerializer


def curriculum_list_view(request):
    """Public curriculum catalog page."""
    courses = Course.objects.filter(status=PublishStatus.PUBLISHED)
    return render(
        request,
        'curriculum/list.html',
        {
            'page_title': 'Curriculum',
            'courses': courses,
        },
    )


class CourseListCreateAPIView(generics.ListCreateAPIView):
    """List published courses (public) or create a course (admin)."""
    serializer_class = CourseSerializer
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        if self.request.user and self.request.user.is_staff:
            return Course.objects.prefetch_related('modules').all()
        return Course.objects.prefetch_related('modules').filter(
            status=PublishStatus.PUBLISHED
        )

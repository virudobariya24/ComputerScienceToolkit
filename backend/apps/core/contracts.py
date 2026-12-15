"""Mentor-owned shared contracts, constants, and API response envelopes."""
from rest_framework import status
from rest_framework.response import Response


class Role:
    STUDENT = 'student'
    MENTOR = 'mentor'
    ADMIN = 'admin'


class PublishStatus:
    DRAFT = 'draft'
    PUBLISHED = 'published'
    ARCHIVED = 'archived'

    CHOICES = (
        (DRAFT, 'Draft'),
        (PUBLISHED, 'Published'),
        (ARCHIVED, 'Archived'),
    )


def success_response(data=None, message='OK', http_status=status.HTTP_200_OK):
    """Standard API success envelope used across all apps."""
    return Response(
        {
            'success': True,
            'message': message,
            'data': data,
        },
        status=http_status,
    )


def error_response(message='An error occurred', code='error', details=None, http_status=status.HTTP_400_BAD_REQUEST):
    """Standard API error envelope used across all apps."""
    payload = {
        'success': False,
        'error': {
            'code': code,
            'message': message,
        },
    }
    if details is not None:
        payload['error']['details'] = details
    return Response(payload, status=http_status)

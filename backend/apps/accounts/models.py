"""Account profile model extending Django's User with shared core Role."""
from django.conf import settings
from django.db import models

from apps.core.contracts import Role
from apps.core.models import TimeStampedModel


class UserProfile(TimeStampedModel):
    """Stores role and bio metadata for a user account."""
    ROLE_CHOICES = (
        (Role.STUDENT, 'Student'),
        (Role.MENTOR, 'Mentor'),
        (Role.ADMIN, 'Admin'),
    )

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile',
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=Role.STUDENT)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f'{self.user.username} ({self.role})'

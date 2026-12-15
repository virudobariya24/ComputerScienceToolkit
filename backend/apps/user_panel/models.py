"""User Panel models connecting authenticated users to Curriculum courses."""
from django.conf import settings
from django.db import models

from apps.core.models import TimeStampedModel
from apps.curriculum.models import Course


class UserEnrollment(TimeStampedModel):
    """Tracks a user's enrolled course in the User Panel."""
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='enrollments',
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='enrollments',
    )
    progress_percent = models.PositiveSmallIntegerField(default=0)

    class Meta:
        unique_together = ('user', 'course')
        ordering = ['-updated_at']

    def __str__(self):
        return f'{self.user} -> {self.course} ({self.progress_percent}%)'

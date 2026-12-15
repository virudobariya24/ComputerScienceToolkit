"""Models for the Public Website app."""
from django.db import models

from apps.core.contracts import PublishStatus
from apps.core.models import SluggedModel


class PublicAnnouncement(SluggedModel):
    """Publicly visible announcement or landing page highlight."""
    title = models.CharField(max_length=200)
    summary = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=PublishStatus.CHOICES,
        default=PublishStatus.DRAFT,
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

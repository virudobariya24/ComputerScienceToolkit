"""Curriculum models (courses and modules)."""
from django.db import models

from apps.core.contracts import PublishStatus
from apps.core.models import SluggedModel, TimeStampedModel


class Course(SluggedModel):
    """A Computer Science curriculum course."""
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=PublishStatus.CHOICES,
        default=PublishStatus.DRAFT,
    )

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title


class Module(TimeStampedModel):
    """A lesson module belonging to a Course."""
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='modules')
    title = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f'{self.course.title} - {self.title}'

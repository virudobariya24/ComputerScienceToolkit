"""Shared abstract base models."""
from django.db import models


class TimeStampedModel(models.Model):
    """Adds created_at and updated_at timestamps to any model."""
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class SluggedModel(TimeStampedModel):
    """Adds a unique slug alongside timestamps."""
    slug = models.SlugField(max_length=140, unique=True)

    class Meta:
        abstract = True

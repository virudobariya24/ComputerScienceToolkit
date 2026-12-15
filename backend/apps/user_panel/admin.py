from django.contrib import admin

from .models import UserEnrollment


@admin.register(UserEnrollment)
class UserEnrollmentAdmin(admin.ModelAdmin):
    list_display = ('user', 'course', 'progress_percent', 'updated_at')
    list_filter = ('course',)
    search_fields = ('user__username', 'course__title')

from django.contrib import admin

from .models import PublicAnnouncement


@admin.register(PublicAnnouncement)
class PublicAnnouncementAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('title', 'summary')
    prepopulated_fields = {'slug': ('title',)}

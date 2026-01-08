from django.contrib import admin
from .models import Organization, Volunteer, Event, Participation, Announcement

@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "city", "created_at")
    search_fields = ("name", "city")

@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "phone", "organization", "created_at")
    search_fields = ("user__username", "user__email", "phone")
    list_select_related = ("organization", "user")

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "organization", "start_at", "end_at", "capacity", "created_by")
    search_fields = ("title", "organization__name")
    list_select_related = ("organization", "created_by")

@admin.register(Participation)
class ParticipationAdmin(admin.ModelAdmin):
    list_display = ("id", "event", "volunteer", "status", "created_at")
    list_select_related = ("event", "volunteer", "volunteer__user")
    list_filter = ("status",)

@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "organization", "published_at", "is_active")
    list_select_related = ("organization",)
    list_filter = ("is_active",)

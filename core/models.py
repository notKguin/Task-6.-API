from django.db import models
from django.contrib.auth.models import User

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Organization(TimeStampedModel):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True)
    city = models.CharField(max_length=120, blank=True)

    def __str__(self) -> str:
        return self.name

class Volunteer(TimeStampedModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="volunteer_profile")
    phone = models.CharField(max_length=32, blank=True)
    bio = models.TextField(blank=True)
    organization = models.ForeignKey(
        Organization, on_delete=models.SET_NULL, null=True, blank=True, related_name="volunteers"
    )

    def __str__(self) -> str:
        return f"{self.user.username}"

class Event(TimeStampedModel):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="events")
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=255, blank=True)
    start_at = models.DateTimeField()
    end_at = models.DateTimeField()
    capacity = models.PositiveIntegerField(default=0)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="created_events")

    class Meta:
        ordering = ["-start_at"]

    def __str__(self) -> str:
        return self.title

class Participation(TimeStampedModel):
    class Status(models.TextChoices):
        APPLIED = "APPLIED", "Подал заявку"
        APPROVED = "APPROVED", "Одобрено"
        REJECTED = "REJECTED", "Отклонено"
        CANCELLED = "CANCELLED", "Отменено"

    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="participations")
    volunteer = models.ForeignKey(Volunteer, on_delete=models.CASCADE, related_name="participations")
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.APPLIED)

    class Meta:
        unique_together = ("event", "volunteer")
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.volunteer} -> {self.event} ({self.status})"

class Announcement(TimeStampedModel):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="announcements")
    title = models.CharField(max_length=255)
    content = models.TextField()
    published_at = models.DateTimeField()
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-published_at"]

    def __str__(self) -> str:
        return self.title

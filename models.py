from django.conf import settings
from django.db import models
from django.utils import timezone

class Event(models.Model):
    CATEGORY_CHOICES = [
        ("TECH", "Technology"), ("CULT", "Cultural"), ("SPORT", "Sports"),
        ("WORK", "Workshop"), ("OTHER", "Other"),
    ]
    title = models.CharField(max_length=160)
    description = models.TextField()
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default="OTHER")
    venue = models.CharField(max_length=180)
    event_date = models.DateTimeField()
    registration_deadline = models.DateTimeField()
    capacity = models.PositiveIntegerField(default=100)
    image = models.ImageField(upload_to="events/", blank=True, null=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="created_events")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["event_date"]

    def __str__(self):
        return self.title

    @property
    def registered_count(self):
        return self.registrations.count()

    @property
    def is_registration_open(self):
        return timezone.now() < self.registration_deadline and self.registered_count < self.capacity

class Registration(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="registrations")
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="event_registrations")
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["event", "student"], name="unique_event_student")]
        ordering = ["-registered_at"]

    def __str__(self):
        return f"{self.student} - {self.event}"

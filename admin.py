from django.contrib import admin
from .models import Event, Registration

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "event_date", "venue", "created_by")
    list_filter = ("category", "event_date")
    search_fields = ("title", "venue", "description")

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("event", "student", "registered_at")
    search_fields = ("event__title", "student__username")

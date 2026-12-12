from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.views import LoginView
from django.db import IntegrityError
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import SignUpForm, EventForm
from .models import Event, Registration

def home(request):
    events = Event.objects.filter(event_date__gte=timezone.now()).select_related("created_by")[:6]
    return render(request, "events/home.html", {"events": events})

def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account was created successfully.")
            return redirect("dashboard")
    else:
        form = SignUpForm()
    return render(request, "registration/signup.html", {"form": form})

@login_required
def dashboard(request):
    my_registrations = Registration.objects.filter(student=request.user).select_related("event")
    managed_events = Event.objects.filter(created_by=request.user)
    return render(request, "events/dashboard.html", {
        "my_registrations": my_registrations, "managed_events": managed_events,
    })

def event_list(request):
    events = Event.objects.filter(event_date__gte=timezone.now()).select_related("created_by")
    category = request.GET.get("category")
    if category:
        events = events.filter(category=category)
    return render(request, "events/event_list.html", {"events": events, "categories": Event.CATEGORY_CHOICES})

def event_detail(request, pk):
    event = get_object_or_404(Event.objects.select_related("created_by"), pk=pk)
    is_registered = request.user.is_authenticated and event.registrations.filter(student=request.user).exists()
    return render(request, "events/event_detail.html", {"event": event, "is_registered": is_registered})

@login_required
def register_event(request, pk):
    if request.method != "POST":
        return redirect("event_detail", pk=pk)
    event = get_object_or_404(Event, pk=pk)
    if not event.is_registration_open:
        messages.error(request, "Registration is closed or the event is full.")
    else:
        try:
            Registration.objects.create(event=event, student=request.user)
            messages.success(request, "You are registered for this event.")
        except IntegrityError:
            messages.info(request, "You have already registered for this event.")
    return redirect("event_detail", pk=pk)

@login_required
def create_event(request):
    if request.method == "POST":
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            event = form.save(commit=False)
            event.created_by = request.user
            event.save()
            messages.success(request, "Event created successfully.")
            return redirect("event_detail", pk=event.pk)
    else:
        form = EventForm()
    return render(request, "events/event_form.html", {"form": form})

@login_required
def edit_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if event.created_by != request.user and not request.user.is_staff:
        messages.error(request, "You are not allowed to edit this event.")
        return redirect("event_detail", pk=pk)
    if request.method == "POST":
        form = EventForm(request.POST, request.FILES, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, "Event updated.")
            return redirect("event_detail", pk=pk)
    else:
        form = EventForm(instance=event)
    return render(request, "events/event_form.html", {"form": form, "editing": True})

@login_required
def cancel_registration(request, pk):
    if request.method == "POST":
        registration = get_object_or_404(Registration, pk=pk, student=request.user)
        registration.delete()
        messages.success(request, "Your registration was cancelled.")
    return redirect("dashboard")

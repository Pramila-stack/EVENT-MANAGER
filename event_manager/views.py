from datetime import timedelta

from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import ListView,CreateView,View,UpdateView
from django.utils import timezone

from event_manager.forms import EventForm, ReminderForm
from event_manager.models import Event

from django.contrib.auth.mixins import LoginRequiredMixin
# Create your views here.

class EventListView(LoginRequiredMixin,ListView):
    model = Event
    template_name = "event_list.html"
    context_object_name = "events"

    def get_queryset(self):
        queryset = Event.objects.filter(user=self.request.user).order_by("-created_at")

        today = timezone.now().date()

        week_later = today + timedelta(days=7)
        month_later = today + timedelta(days=30)

        filter_type = self.request.GET.get("filter")

        if filter_type == "day":
            return queryset.filter(date=today)
        
        elif filter_type == "week":
            return queryset.filter(date__range=[today,week_later])
        
        elif filter_type == "month":
            return queryset.filter(date__range = [today,month_later])
        
        return queryset
    

class EventCreateView(LoginRequiredMixin,CreateView):
    model = Event
    template_name = "event_create.html"
    form_class = EventForm
    success_url = reverse_lazy("event-list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    
class MarkAttendedView(LoginRequiredMixin,View):
    def post(self,request,pk):
        event = get_object_or_404(Event,pk=pk,user=self.request.user)
        event.is_attended = True
        event.save()
        return redirect("event-list")
    
class MarkNotAttendedView(LoginRequiredMixin,View):
    def post(self,request,pk):
        event = get_object_or_404(Event,pk=pk,user=self.request.user)
        event.is_attended = False
        event.save()
        return redirect("event-list")
    
class SetReminderView(LoginRequiredMixin,UpdateView):
    model = Event
    template_name = "set_reminder.html"
    form_class = ReminderForm
    success_url = reverse_lazy("event-list")

    
class EventDeleteView(LoginRequiredMixin,View):
    def post(self,request,pk):
        event = get_object_or_404(Event,pk=pk,user=self.request.user)
        event.delete()
        return redirect("event-list")
    
    

from django import forms

from event_manager.models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ["title","date"]

class ReminderForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['reminder_time']

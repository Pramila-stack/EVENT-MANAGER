from django.urls import path

from event_manager import views

urlpatterns = [
    path('',views.EventListView.as_view(),name="event-list"),
    path("event-create/",views.EventCreateView.as_view(),name="event-create"),
    path('mark-attend/<int:pk>/',views.MarkAttendedView.as_view(),name="mark-attend"),
    path('mark-noattend/<int:pk>/',views.MarkNotAttendedView.as_view(),name="mark-noattend"),
    path('set-reminder/<int:pk>/',views.SetReminderView.as_view(),name="set-reminder"),
    path("delete-event/<int:pk>/",views.EventDeleteView.as_view(),name="delete-event")
]
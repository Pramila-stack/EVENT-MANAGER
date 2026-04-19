<!-- ListView -->

<!-- filter_type = self.request.GET.get("filter") -->

Reads query parameter filter from URL.
Example URL:
/events/?filter=week
filter_type will be "week".


<!-- b️⃣ today = timezone.now().date() -->

Gets the current date in your timezone.
Important for day/week/month filtering.

<!-- 5c️⃣ queryset = Event.objects.filter(user=self.request.user) -->

Fetches only events that belong to the logged-in user.
Important: Without this, all users would see all events (security risk).

<!-- Filtering Logic -->

<!-- Day
if filter_type == "day":
    return queryset.filter(date=today) -->
Shows only events for today.

<!-- Week
elif filter_type == "week":
    week_later = today + timedelta(days=7)
    return queryset.filter(date__range=[today, week_later]) -->
Shows events from today to 7 days later.
date__range = inclusive range filter in Django ORM.

<!-- Month
elif filter_type == "month":
    month_later = today + timedelta(days=30)
    return queryset.filter(date__range=[today, month_later]) -->
Shows events from today to 30 days later.

Default
return queryset

If no filter, show all events of the logged-in user.
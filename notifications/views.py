from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from notifications.models import Notification

# Create your views here.
@login_required
def notificationsPage(request):
    notifications = Notification.objects.filter(recipient=request.user).select_related('actor', 'post')
    unread_count = notifications.filter(is_read=False).count()

    context = {
        'notifications': notifications,
        'unread_count': unread_count,
    }
    return render(request, 'notifications.html', context)


@login_required
def markAllReadPage(request):
    if request.method == 'POST':
        Notification.objects.filter(recipient=request.user, is_read=False).update(is_read=True)
    return redirect('notifications')
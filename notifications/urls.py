from django.urls import path
from .views import notificationsPage, markAllReadPage

urlpatterns = [
    path('', notificationsPage, name='notifications'),
    path('mark-all-read/', markAllReadPage, name='mark_all_read'),
]
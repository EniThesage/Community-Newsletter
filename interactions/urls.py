from django.urls import path
from interactions.views import *

urlpatterns = [
    path('save/<int:post_id>/', toggleSavePage, name='toggle_save'),
    path('like/<int:post_id>/', toggleLikePage, name='toggle_like'),
    path('comment-like/<int:comment_id>/', toggleCommentLikePage, name='toggle_comment_like'),
    path('comment/<int:post_id>/', addCommentPage, name='add_comment'),
    path('comment/<int:comment_id>/delete/', deleteCommentPage, name='delete_comment'),
]
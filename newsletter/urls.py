from django.urls import path
from newsletter.views import *
from notifications.views import notificationsPage

urlpatterns = [
   path('', homePage, name='home'),
   path('explore/', explorePage, name='explore'),
   path('dashboard/', dashboardPage, name='dashboard'),
   path('my-posts/', myPostsPage, name='my_posts'),
   path('posts/<int:post_id>/delete/', deletePostPage, name='delete_post'),
   path('posts/create/', createPostPage, name='create_post'),
   path('admin-panel/', adminPanelPage, name='admin_panel'),
   path('saved/', savedPage, name='saved'),
   path('', notificationsPage, name='notifications'),
   path('post/<slug:slug>/', postDetailPage, name='post_detail'),
   path('posts/<int:post_id>/edit/', editPostPage, name='edit_post'),
]

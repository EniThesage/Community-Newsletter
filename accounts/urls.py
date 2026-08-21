from django.urls import path
from accounts.views import *

urlpatterns = [
    path('signup/', signupPage, name='signup'),
    path('login/', loginPage, name='login'),
    path('logout/', logoutPage, name='logout'),
    path('profile/edit/', editProfilePage, name='edit_profile'),
    path('profile/<str:username>/', profilePage, name='profile'),
    path('settings/', settingsPage, name='settings'),
    path('settings/theme/', updateThemePage, name='update_theme'),
    path('settings/delete-account/', deleteAccountPage, name='delete_account'),
]
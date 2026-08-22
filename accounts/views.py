from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login,authenticate, logout, update_session_auth_hash
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from accounts.forms import SignupForm, EmailLoginForm, ProfileEditForm, AccountPasswordChangeForm, NotificationPreferenceForm
from accounts.models import NotificationPreference
from django.contrib import messages
from newsletter.models import Post
from interactions.models import Like, SavedPost
from django.http import JsonResponse
from django.views.decorators.http import require_POST

def signupPage(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user, backend='accounts.backends.EmailBackend')
            request.session['is_new_user'] = True
            return redirect('home')
    else:
        form = SignupForm()

    return render(request, 'signup.html', {'form': form})

def loginPage(request):
    if request.method == 'POST':
        form = EmailLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return render(request, 'dashboard.html')
    else:
        form = EmailLoginForm()

    return render(request, 'login.html', {'form': form})

def logoutPage(request):
    logout(request)
    return redirect('home')


def profilePage(request, username):
    profile_user = get_object_or_404(User, username=username)

    published_posts = (
        Post.objects
        .filter(author=profile_user, status='published')
        .select_related('category')
        .order_by('-created_at')
    )

    posts_count = published_posts.count()
    likes_received = Like.objects.filter(post__author=profile_user, post__status='published').count()

    context = {
        'profile_user': profile_user,
        'posts': published_posts,
        'posts_count': posts_count,
        'likes_received': likes_received,
        'is_own_profile': request.user.is_authenticated and request.user == profile_user,
    }

    return render(request, 'profile.html', context)


@login_required
def editProfilePage(request):
    profile = request.user.profile

    if request.method == 'POST':
        form = ProfileEditForm(request.POST, request.FILES, instance=profile, user=request.user)
        if form.is_valid():
            form.save()
            return redirect('profile', username=request.user.username)
    else:
        form = ProfileEditForm(instance=profile, user=request.user)

    return render(request, 'profile_edit.html', {'form': form})

@login_required
@require_POST
def updateThemePage(request):
    theme = request.POST.get('theme')
    if theme in ['light', 'dark', 'system']:
        request.user.profile.theme = theme
        request.user.profile.save()
    return JsonResponse({'status': 'ok'})

@login_required
def settingsPage(request):
    tab = request.GET.get('tab', 'account')
    context = {'active_tab': tab}

    if tab == 'account':
        if request.method == 'POST':
            form = ProfileEditForm(request.POST, request.FILES, instance=request.user.profile, user=request.user)
            if form.is_valid():
                form.save()
                messages.success(request, 'Profile updated successfully.')
                return redirect('/accounts/settings/?tab=account')
        else:
            form = ProfileEditForm(instance=request.user.profile, user=request.user)
        context['account_form'] = form

    elif tab == 'security':
        if request.method == 'POST':
            form = AccountPasswordChangeForm(request.user, request.POST)
            if form.is_valid():
                user = form.save()
                update_session_auth_hash(request, user)
                messages.success(request, 'Password updated successfully.')
                return redirect('/accounts/settings/?tab=security')
        else:
            form = AccountPasswordChangeForm(request.user)
        context['password_form'] = form

    elif tab == 'appearance':
        if request.method == 'POST':
            theme = request.POST.get('theme')
            if theme in ['light', 'dark', 'system']:
                request.user.profile.theme = theme
                request.user.profile.save()
            return redirect('/accounts/settings/?tab=appearance')
        context['current_theme'] = request.user.profile.theme

    elif tab == 'notifications':
        prefs, _ = NotificationPreference.objects.get_or_create(user=request.user)
        if request.method == 'POST':
            form = NotificationPreferenceForm(request.POST, instance=prefs)
            if form.is_valid():
                form.save()
                messages.success(request, 'Preferences saved.')
                return redirect('/accounts/settings/?tab=notifications')
        else:
            form = NotificationPreferenceForm(instance=prefs)
        context['notif_form'] = form

    return render(request, 'settings.html', context)


@login_required
def deleteAccountPage(request):
    if request.method == 'POST':
        user = request.user
        logout(request)
        user.delete()
        messages.success(request, 'Your account has been deleted.')
        return redirect('home')
    return redirect('/accounts/settings/?tab=danger')
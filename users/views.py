from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods

from .forms import RegisterForm, ProfileEditForm
from .models import User


@require_http_methods(['GET', 'POST'])
def register_view(request):
    if request.user.is_authenticated:
        return redirect('posts:feed')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully. Welcome!')
            return redirect('posts:feed')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = RegisterForm()
    return render(request, 'users/register.html', {'form': form})


@require_http_methods(['GET', 'POST'])
def login_view(request):
    if request.user.is_authenticated:
        return redirect('posts:feed')
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            next_url = request.GET.get('next') or 'posts:feed'
            return redirect(next_url)
        messages.error(request, 'Invalid username or password.')
    return render(request, 'users/login.html')


@require_http_methods(['GET', 'POST'])
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('users:login')


@login_required
@require_http_methods(['GET', 'POST'])
def profile_view(request, username=None):
    if username is None:
        return redirect('users:profile', username=request.user.username)
    try:
        profile_user = User.objects.get(username=username)
    except User.DoesNotExist:
        messages.error(request, 'User not found.')
        return redirect('posts:feed')
    is_own = request.user == profile_user
    is_following = False
    if not is_own and request.user.is_authenticated:
        is_following = hasattr(profile_user, 'followers') and profile_user.followers.filter(
            follower=request.user
        ).exists()
    posts = profile_user.post_set.all().order_by('-created_at')
    context = {
        'profile_user': profile_user,
        'is_own': is_own,
        'is_following': is_following,
        'posts': posts,
    }
    return render(request, 'users/profile.html', context)


@login_required
@require_http_methods(['GET', 'POST'])
def profile_edit_view(request):
    if request.method == 'POST':
        form = ProfileEditForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('users:profile', username=request.user.username)
        messages.error(request, 'Please correct the errors below.')
    else:
        form = ProfileEditForm(instance=request.user)
    return render(request, 'users/profile_edit.html', {'form': form})

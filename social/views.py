from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.http import JsonResponse

from .models import Follow
from posts.models import Post


@login_required
@require_POST
def follow_toggle_view(request, username):
    if username == request.user.username:
        return redirect('users:profile', username=username)
    from users.models import User
    target = get_object_or_404(User, username=username)
    follow, created = Follow.objects.get_or_create(follower=request.user, following=target)
    if not created:
        follow.delete()
    next_url = request.POST.get('next') or request.GET.get('next') or request.META.get('HTTP_REFERER') or '/'
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        is_following = Follow.objects.filter(follower=request.user, following=target).exists()
        return JsonResponse({'is_following': is_following, 'followers_count': target.followers_count()})
    return redirect(next_url)


@login_required
@require_POST
def like_toggle_view(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    if post.likes.filter(pk=request.user.pk).exists():
        post.likes.remove(request.user)
        liked = False
    else:
        post.likes.add(request.user)
        liked = True
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'liked': liked,
            'likes_count': post.likes.count(),
        })
    next_url = request.POST.get('next') or request.META.get('HTTP_REFERER') or '/'
    return redirect(next_url)

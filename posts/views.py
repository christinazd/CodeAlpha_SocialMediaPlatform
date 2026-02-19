from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods, require_POST

from .models import Post
from .forms import PostForm


@require_http_methods(['GET'])
def feed_view(request):
    posts = Post.objects.select_related('user').prefetch_related('likes', 'comment_set').all()
    context = {'posts': posts}
    return render(request, 'posts/feed.html', context)


@login_required
@require_http_methods(['GET', 'POST'])
def create_post_view(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            messages.success(request, 'Post created successfully!')
            return redirect('posts:feed')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = PostForm()
    return render(request, 'posts/create_post.html', {'form': form})


@login_required
@require_POST
def delete_post_view(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.user != request.user:
        messages.error(request, 'You can only delete your own posts.')
        return redirect('posts:feed')
    post.delete()
    messages.success(request, 'Post deleted.')
    return redirect(request.POST.get('next') or 'posts:feed')

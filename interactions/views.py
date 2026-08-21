from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from newsletter.models import Post
from interactions.models import SavedPost, Like, Comment, CommentLike

# Create your views here.
@login_required
def toggleSavePage(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    saved, created = SavedPost.objects.get_or_create(user=request.user, post=post)
    if not created:
        saved.delete()
    next_url = request.POST.get('next') or request.META.get('HTTP_REFERER') or '/'
    return redirect(next_url)


@login_required
@require_POST
def toggleLikePage(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    like, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created:
        like.delete()
    next_url = request.POST.get('next') or request.META.get('HTTP_REFERER') or '/'
    return redirect(next_url)


@login_required
@require_POST
def toggleCommentLikePage(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    like, created = CommentLike.objects.get_or_create(user=request.user, comment=comment)
    if not created:
        like.delete()
    next_url = request.POST.get('next') or request.META.get('HTTP_REFERER') or '/'
    return redirect(next_url)


@login_required
@require_POST
def addCommentPage(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    content = request.POST.get('content', '').strip()
    parent_id = request.POST.get('parent_id')

    if content:
        parent = None
        if parent_id:
            parent = get_object_or_404(Comment, id=parent_id, post=post)

        Comment.objects.create(post=post, author=request.user, content=content, parent=parent)

    next_url = request.POST.get('next') or request.META.get('HTTP_REFERER') or '/'
    return redirect(next_url)

@login_required
@require_POST
def deleteCommentPage(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id, author=request.user)
    next_url = request.POST.get('next') or '/'
    comment.delete()
    return redirect(next_url)
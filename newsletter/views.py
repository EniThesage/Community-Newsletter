from django.http import request
from django.shortcuts import render, get_object_or_404
from django.db.models import Count, F, Q, Sum
from newsletter.models import Post, Category
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from interactions.models import Like, Comment, SavedPost, CommentLike
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect
from newsletter.forms import PostForm
from django.utils.html import strip_tags
from interactions.models import SavedPost, Like, Comment
from django.contrib.admin.views.decorators import staff_member_required



# Create your views here.
def homePage(request):
    featured_posts = []
    seen_categories = set()

    recent_posts = (
        Post.objects
        .filter(status='published')
        .select_related('category', 'author')
        .order_by('-created_at')
    )

    for post in recent_posts:
        if post.category_id not in seen_categories:
            featured_posts.append(post)
            seen_categories.add(post.category_id)
        if len(featured_posts) == 5:
            break

    
    top_categories = (
        Category.objects
        .annotate(published_count=Count('posts', filter=Q(posts__status='published')))
        .order_by('-published_count')[:4]
    )

    top_category_ids = [cat.id for cat in top_categories]

    latest_posts = (
        Post.objects
        .filter(status='published', category_id__in=top_category_ids)
        .select_related('category', 'author')
        .order_by('-created_at')[:4]
    )


    trending_posts = (
        Post.objects
        .filter(status='published')
        .annotate(
            like_total=Count('likes', distinct=True),
            comment_total=Count('comments', distinct=True),
        )
        .annotate(interaction_total=F('like_total') + F('comment_total'))
        .select_related('category', 'author')
        .order_by('-interaction_total')[:5]
    )

    categories = (
        Category.objects
        .annotate(published_count=Count('posts', filter=Q(posts__status='published')))
        .order_by('name')
    )

    saved_post_ids = set()
    if request.user.is_authenticated:
        saved_post_ids = set(SavedPost.objects.filter(user=request.user).values_list('post_id', flat=True))

    context = {
        'featured_posts': featured_posts,
        'latest_posts': latest_posts,
        'trending_posts': trending_posts,
        'categories': categories,
        'saved_post_ids': saved_post_ids,
    }

    return render(request, 'home.html', context)


def explorePage(request):
    query = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category', 'all')
    sort = request.GET.get('sort', 'latest')

    posts = (
        Post.objects
        .filter(status='published')
        .select_related('category', 'author')
        .annotate(
            like_total=Count('likes', distinct=True),
            comment_total=Count('comments', distinct=True),
        )
    )

    if query:
        posts = posts.filter(
            Q(title__icontains=query) |
            Q(excerpt__icontains=query) |
            Q(content__icontains=query) |
            Q(author__first_name__icontains=query) |
            Q(author__last_name__icontains=query) |
            Q(author__username__icontains=query)
        )

    if category_slug != 'all':
        posts = posts.filter(category__slug=category_slug)

    sort_map = {
        'latest': '-created_at',
        'oldest': 'created_at',
        'popular': '-views_count',
        'most_liked': '-like_total',
        'most_commented': '-comment_total',
    }
    posts = posts.order_by(sort_map.get(sort, '-created_at'))

    paginator = Paginator(posts, 4)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.annotate(
        published_count=Count('posts', filter=Q(posts__status='published'))
    ).order_by('name')

    saved_post_ids = set()
    if request.user.is_authenticated:
        saved_post_ids = set(SavedPost.objects.filter(user=request.user).values_list('post_id', flat=True))

    context = {
        'page_obj': page_obj,
        'categories': categories,
        'query': query,
        'active_category': category_slug,
        'active_sort': sort,
        'total_count': paginator.count,
        'sort_options': [
            ('latest', 'Latest'),
            ('oldest', 'Oldest'),
            ('popular', 'Most Popular'),
            ('most_liked', 'Most Liked'),
            ('most_commented', 'Most Commented'),
        ],
        'saved_post_ids': saved_post_ids,
    }

    return render(request, 'explore.html', context)

@login_required
def dashboardPage(request):
    is_new_user = request.session.pop('is_new_user', False)
    user_posts = Post.objects.filter(author=request.user)

    total_posts = user_posts.count()
    published_count = user_posts.filter(status='published').count()
    draft_count = user_posts.filter(status='draft').count()

    total_views = user_posts.aggregate(total=Sum('views_count'))['total'] or 0

    total_likes = Like.objects.filter(post__author=request.user).count()
    total_comments = Comment.objects.filter(post__author=request.user).count()

    recent_posts = (
        user_posts
        .select_related('category')
        .annotate(
            like_total=Count('likes', distinct=True),
            comment_total=Count('comments', distinct=True),
        )
        .order_by('-created_at')[:5]
    )

    context = {
        'is_new_user': is_new_user,
        'total_posts': total_posts,
        'published_count': published_count,
        'draft_count': draft_count,
        'total_views': total_views,
        'total_likes': total_likes,
        'total_comments': total_comments,
        'recent_posts': recent_posts,
    }

    return render(request, 'dashboard.html', context)


@login_required
def myPostsPage(request):
    status_filter = request.GET.get('status', 'all')

    posts = (
        Post.objects
        .filter(author=request.user)
        .select_related('category')
        .annotate(
            like_total=Count('likes', distinct=True),
            comment_total=Count('comments', distinct=True),
        )
        .order_by('-created_at')
    )

    if status_filter == 'published':
        posts = posts.filter(status='published')
    elif status_filter == 'drafts':
        posts = posts.filter(status='draft')

    context = {
        'posts': posts,
        'active_status': status_filter,
    }

    return render(request, 'my_posts.html', context)


@login_required
def deletePostPage(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)

    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deleted successfully.')
        return redirect('my_posts')

    return redirect('my_posts')

@login_required
def createPostPage(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user

            action = request.POST.get('action', 'draft')
            post.status = 'published' if action == 'publish' else 'draft'

            if not post.excerpt:
                plain_text = strip_tags(post.content)
                post.excerpt = plain_text[:280]

            post.save()

            if post.status == 'published':
                messages.success(request, 'Newsletter published successfully.')
            else:
                messages.success(request, 'Draft saved.')

            return redirect('my_posts')
    else:
        form = PostForm()

    context = {'form': form}
    return render(request, 'create_post.html', context)

@login_required
def savedPage(request):
    saved_items = (
        SavedPost.objects
        .filter(user=request.user)
        .select_related('post', 'post__category', 'post__author')
        .order_by('-created_at')
    )

    context = {'saved_items': saved_items}
    return render(request, 'saved.html', context)

from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum

@staff_member_required
def adminPanelPage(request):
    tab = request.GET.get('tab', 'overview')

    total_users = User.objects.count()
    total_posts = Post.objects.count()
    published_count = Post.objects.filter(status='published').count()
    draft_count = Post.objects.filter(status='draft').count()
    total_comments = Comment.objects.count()
    total_likes = Like.objects.count()

    context = {
        'active_tab': tab,
        'total_users': total_users,
        'total_posts': total_posts,
        'published_count': published_count,
        'draft_count': draft_count,
        'total_comments': total_comments,
        'total_likes': total_likes,
    }

    if tab == 'users':
        context['users'] = (
            User.objects
            .annotate(post_count=Count('posts', distinct=True))
            .order_by('-date_joined')
        )
    elif tab == 'posts':
        context['posts'] = (
            Post.objects
            .select_related('author', 'category')
            .order_by('-created_at')
        )
    elif tab == 'comments':
        context['comments'] = (
            Comment.objects
            .select_related('author', 'post')
            .order_by('-created_at')[:100]
        )

    return render(request, 'admin_panel.html', context)

def postDetailPage(request, slug):
    post = get_object_or_404(
        Post.objects.select_related('category', 'author'),
        slug=slug, status='published'
    )

    Post.objects.filter(id=post.id).update(views_count=F('views_count') + 1)
    post.refresh_from_db()

    comments = (
        post.comments
        .filter(parent__isnull=True)
        .select_related('author')
        .prefetch_related('replies__author')
    )

    user_liked_post = False
    user_saved_post = False
    liked_comment_ids = set()
    liked_post_ids = set()
    saved_post_ids = set()

    if request.user.is_authenticated:
        liked_post_ids = set(Like.objects.filter(user=request.user).values_list('post_id', flat=True))
        saved_post_ids = set(SavedPost.objects.filter(user=request.user).values_list('post_id', flat=True))
        user_liked_post = Like.objects.filter(user=request.user, post=post).exists()
        user_saved_post = SavedPost.objects.filter(user=request.user, post=post).exists()
        liked_comment_ids = set(
            CommentLike.objects.filter(user=request.user, comment__post=post).values_list('comment_id', flat=True)
        )

    context = {
        'post': post,
        'comments': comments,
        'user_liked_post': user_liked_post,
        'user_saved_post': user_saved_post,
        'liked_comment_ids': liked_comment_ids,
    }

    return render(request, 'post_detail.html', context)

@login_required
def editPostPage(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            updated_post = form.save(commit=False)
            action = request.POST.get('action', 'draft')
            updated_post.status = 'published' if action == 'publish' else 'draft'

            if not updated_post.excerpt:
                plain_text = strip_tags(updated_post.content)
                updated_post.excerpt = plain_text[:280]

            updated_post.save()
            messages.success(request, 'Newsletter updated successfully.')
            return redirect('my_posts')
    else:
        form = PostForm(instance=post)

    context = {'form': form, 'post': post, 'is_edit': True}
    return render(request, 'create_post.html', context)
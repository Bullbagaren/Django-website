from django.shortcuts import get_object_or_404, render

from .models import Post

LATEST_POSTS_COUNT = 6


def home(request):
    posts = Post.published.all()[:LATEST_POSTS_COUNT]
    return render(request, 'blog/home.html', {'posts': posts})


def post_detail(request, slug):
    post = get_object_or_404(Post.published, slug=slug)
    return render(request, 'blog/post_detail.html', {'post': post})

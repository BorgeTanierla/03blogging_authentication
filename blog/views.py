from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from .forms import PostForm
from django.contrib.auth.decorators import login_required


def home(request):
    return render(request, 'blog/home.html')


@login_required(login_url='home')
def list_view(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'blog/list_view.html', {
        'posts': posts
    })


def create_view(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = PostForm()
    return render(request, 'blog/create_view.html', {
        'form': form
    })


def detail_view(request, id):
    post = get_object_or_404(Post, id=id)
    return render(request, 'blog/detail_view.html', {
        'post': post
    })


def update_view(request, id):
    post = get_object_or_404(Post, id=id)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = PostForm(instance=post)
    return render(request, 'blog/update_view.html', {
        'form': form
    })


def delete_view(request, id):
    post = Post.objects.get(id=id)
    if request.method == 'POST':
        post.delete()
        return redirect('list')
    return render(request, 'blog/delete_view.html', {
        'post': post
    })

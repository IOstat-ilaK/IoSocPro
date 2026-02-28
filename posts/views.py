from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post
from django.http import HttpResponseForbidden
from .forms import PostForm
from comments.forms import CommentForm


def feed_view(request):
    posts = Post.objects.select_related('author').all()
    return render(request, 'main.html', {'posts': posts})

@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('main')
    else:
        form = PostForm()
    return render(request, 'posts/create_post.html', {'form': form})

@login_required
def edit_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if post.author != request.user:
        return HttpResponseForbidden("Ты не можешь редактировать этот пост.")

    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('main')
    else:
        form = PostForm(instance=post)

    return render(request, 'posts/edit_post.html', {'form': form})


@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if post.author != request.user:
        return HttpResponseForbidden("Ты не можешь удалить этот пост.")

    if request.method == "POST":
        post.delete()
        return redirect('main')

    return render(request, 'posts/delete_post.html', {'post': post})



def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.user.is_authenticated:
        comment_form = CommentForm()
    else:
        comment_form = None

    return render(request, 'posts/post_detail.html', {
        'post': post,
        'comment_form': comment_form,
    })

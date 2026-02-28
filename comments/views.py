from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Comment
from .forms import CommentForm
from posts.models import Post

@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if request.method == 'POST':
        form = CommentForm(request.POST, request.FILES)  # обязательно request.FILES
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            return redirect('posts:detail', pk=post.id)
    else:
        form = CommentForm()
    
    return render(request, 'comments/comment_form.html', {'form': form, 'post': post})



@login_required
def edit_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)

    if comment.author != request.user:
        return redirect('posts:detail', pk=comment.post.id)

    if request.method == 'POST':
        form = CommentForm(request.POST, request.FILES, instance=comment)
        if form.is_valid():
            form.save()
            return redirect('posts:detail', pk=comment.post.id)
    else:
        form = CommentForm(instance=comment)

    return render(request, 'comments/comment_edit.html', {'form': form, 'comment': comment})

@login_required
def delete_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)

    if comment.author == request.user:
        comment.delete()

    return redirect('posts:detail', pk=comment.post.id)

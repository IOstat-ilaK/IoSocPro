from django.shortcuts import render, redirect
from posts.models import Post

def main_view(request):
    posts = Post.objects.select_related('author').all()
    return render(request, 'main.html', {'posts': posts})

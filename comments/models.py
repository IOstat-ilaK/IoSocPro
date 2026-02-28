# comments/models.py
from django.db import models
from django.contrib.auth import get_user_model
from posts.models import Post

User = get_user_model()

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(max_length=500, blank=True)  
    image = models.ImageField(upload_to='comment_images/', blank=True, null=True)  
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']  

    def __str__(self):
        preview = self.text[:20] + "..." if self.text else "Фото"
        return f'{self.author.username}: {preview}'

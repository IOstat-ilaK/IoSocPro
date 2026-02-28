from django.urls import path
from . import views

app_name = 'posts'

urlpatterns = [
    # path('', views.feed_view, name='feed'),
    path('new/', views.create_post, name='create_post'),
    path('<int:post_id>/edit/', views.edit_post, name='edit_post'),
    path('<int:post_id>/delete/', views.delete_post, name='delete_post'),
    path('<int:pk>/', views.post_detail, name='detail'),
]

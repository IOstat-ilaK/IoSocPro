
from django.contrib import admin
from django.urls import path, include
from .views import main_view
from . import views
from django.conf import settings
from django.conf.urls.static import static
from posts import views



urlpatterns = [
    path('', views.feed_view, name='main'),
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('posts/', include('posts.urls')),
    path('comments/', include('comments.urls'))
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
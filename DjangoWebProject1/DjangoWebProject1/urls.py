from django.contrib import admin  # <-- ВОТ ЭТА СТРОКА ОТВЕЧАЕТ ЗА ADMIN
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('links/', views.links, name='links'),
    path('projects/', views.projects, name='projects'),
    path('pool/', views.pool, name='pool'),
    path('registration/', views.registration, name='registration'),
    path('logout/', views.logout_view, name='custom_logout'),
    path('accounts/', include('django.contrib.auth.urls')),
    
    # Новые маршруты
    path('newpost/', views.newpost, name='newpost'),
    path('videopost/', views.videopost, name='videopost'),
    path('blog/', views.blog, name='blog'),                     # <-- Вот эта строка потерялась
    path('blogpost/<int:parametr>/', views.blogpost, name='blogpost'),
    path('newpost/', views.newpost, name='newpost'),
]

# Для отображения картинок и видео в режиме разработки
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)    
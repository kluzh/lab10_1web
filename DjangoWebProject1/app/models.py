from django.db import models
from django.contrib import admin
from datetime import datetime
from django.urls import reverse
from django.contrib.auth.models import User  # <-- Импорт модели User

class Blog(models.Model):
    title = models.CharField(max_length=100, verbose_name="Заголовок статьи")
    short_content = models.TextField(verbose_name="Краткое содержание")
    full_content = models.TextField(verbose_name="Полное содержание")
    posted = models.DateTimeField(default=datetime.now, db_index=True, verbose_name="Опубликована")
    author = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, verbose_name="Автор")
    
    # НОВОЕ ПОЛЕ:
    image = models.ImageField(upload_to='blog_images/', blank=True, null=True, verbose_name="Картинка")

    def __str__(self):
        return self.title

admin.site.register(Blog)
class Comment(models.Model):
    text = models.TextField(verbose_name="Текст комментария")
    date = models.DateTimeField(default=datetime.now, verbose_name="Дата добавления")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор")
    post = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name="comments", verbose_name="Статья")

    def __str__(self):
        return f"Комментарий от {self.author.username} к {self.post.title}"

admin.site.register(Comment)

from django.db import models
from django.urls import reverse


class Article2(models.Model):
    title = models.CharField(max_length=100, verbose_name="Заголовок")
    content = models.TextField(verbose_name="Текст статьи")
    create_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)
    is_published = models.BooleanField(default=True, verbose_name="Опубликовать сразу")
    cat = models.ForeignKey('Category2', on_delete=models.CASCADE, related_name='article', default=1, verbose_name="Категория статьи")

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('article2:read', kwargs={'article_id': self.pk})


class Category2(models.Model):
    name = models.CharField(max_length=100)
    create_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

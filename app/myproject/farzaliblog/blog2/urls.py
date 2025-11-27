from django.urls import path

from .views import create_article, delete_article, update_article, read_article, list_articles, ListArticle, ReadArticle, CreateArticle, UpdateArticle, DeleteArticle

urlpatterns = [
    path('list/', ListArticle.as_view(), name='list'),
    path('create/', CreateArticle.as_view(), name='create'),
    path('read/<int:article_id>/', ReadArticle.as_view(), name='read'),
    path('update/<int:article_id>/', UpdateArticle.as_view(), name='update'),
    path('delete/<int:article_id>/', DeleteArticle.as_view(), name='delete'),
]


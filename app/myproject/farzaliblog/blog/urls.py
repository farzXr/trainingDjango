from django.urls import path
from .views import articles_list, hellow_world, create_article, edit_article, delete_article

urlpatterns = [
    path('articles/', articles_list, name='articles'),
    path('create-article/', create_article, name='create-article'),
    path('edit-article/<int:id_article>/', edit_article, name='edit-article'),
    path('delete-article/<int:id_article>/delete/', delete_article, name='delete-article'),
    path('', hellow_world)
]

from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from .models import Article, Category


def articles_list(request):
    if request.method == 'GET':
        articles = Article.objects.filter(is_published=True)
        context = {'title': 'Блог', 'articles': articles}
        return render(request, 'blog/articles.html', context)


    if request.method == 'POST':
        id = request.POST['id']
        title = request.POST['title']
        content = request.POST['content']
        category = request.POST['category']
        if id:
            article = get_object_or_404(Article, pk=id)
            article.title = title
            article.content = content
            article.category_id = category
            article.save()
            articles = Article.objects.filter(is_published=True)
            context = {'title': 'Блог', 'articles': articles}
            return render(request, 'blog/articles.html', context)
        if not title or not content:
            return render(request, 'blog/articles.html', {'error': 'Заполните все поля'})
        article = Article(title=title, content=content, category_id=category, is_published=True)
        article.save()
        articles = Article.objects.filter(is_published=True)
        context = {'title': 'Блог', 'articles': articles}
        return render(request, 'blog/articles.html', context)


def create_article(request):
    data = {
        'title': 'Напишите новую статью',
        'cats': Category.objects.all(),
    }
    if request.method == 'GET':
        return render(request, 'blog/create_article.html', context=data)

def edit_article(request, id_article):
    if id_article:
        article = get_object_or_404(Article, pk=id_article)
        data = {
            'article' : article,
            'title': f'Редатировать статью {article.title}',
            'cats': Category.objects.all(),
        }
        return render(request, 'blog/create_article.html', context=data)

def delete_article(request, id_article):
    article = get_object_or_404(Article, pk=id_article)
    article.delete()
    articles = Article.objects.filter(is_published=True)
    context = {'title': 'Блог', 'articles': articles}
    return render(request, 'blog/articles.html', context)


def hellow_world(request):
    return HttpResponse('Hello World!')
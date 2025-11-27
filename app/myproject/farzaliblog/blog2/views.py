from django.shortcuts import render
from django.template.defaultfilters import title
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, FormView, UpdateView, DeleteView

from blog2.forms import CreateArticleForm
from blog2.models import Article2


def list_articles(request):
    return render(request, 'blog2/list_article.html')

def read_article(request):
    return render(request, 'blog2/read_article.html')

def create_article(request):
    return render(request, 'blog2/create_article.html')

def update_article(request):
    return render(request, 'blog2/update_article.html')

def delete_article(request):
    return render(request, 'blog2/delete_article.html')

class ListArticle(ListView):
    model = Article2
    template_name = 'blog2/list_article.html'
    context_object_name = 'articles'
    extra_context = {
        'title': 'Блог',
    }

class ReadArticle(DetailView):
    model = Article2
    template_name = 'blog2/read_article.html'
    context_object_name = 'article'
    pk_url_kwarg = 'article_id'
    extra_context = {
        'title': 'Статья'
    }

class CreateArticle(CreateView):
    #form_class = CreateArticleForm
    model = Article2
    fields = ['title', 'content', 'is_published', 'cat']
    template_name = 'blog2/create_article.html'
    extra_context = {
        'title': 'Статья'
    }
    #success_url = reverse_lazy('article2:list' )

class UpdateArticle(UpdateView):
    model = Article2
    fields = ['title', 'content', 'is_published', 'cat']
    template_name = 'blog2/update_article.html'
    pk_url_kwarg = 'article_id'
    extra_context = {
        'title': 'Редактирование статьи'
    }

class DeleteArticle(DeleteView):
    model = Article2
    pk_url_kwarg = 'article_id'
    template_name = 'blog2/delete_article.html'
    context_object_name = 'article'
    success_url = reverse_lazy('article2:list')
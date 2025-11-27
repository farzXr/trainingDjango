from django.shortcuts import render
from rest_framework import generics, viewsets

from .models import Article3
from .serialyzers import ArticleSerializer


'''class ArticleListAPI(generics.ListAPIView):
    queryset = Article3.objects.all()
    serializer_class = ArticleSerializer'''

class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article3.objects.all()
    serializer_class = ArticleSerializer
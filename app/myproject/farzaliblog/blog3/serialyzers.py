from rest_framework import serializers

from .models import Article3


class ArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article3
        fields = '__all__'
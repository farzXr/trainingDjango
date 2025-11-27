from django import forms

from blog2.models import Article2


class CreateArticleForm(forms.ModelForm):
    class Meta:
        model = Article2
        fields = ['title', 'content', 'is_published', 'cat']

from django.shortcuts import render
from .models import Article


def home(request):
    posts = Article.objects.all()
    return render(request, 'archive.html', {'posts': posts})

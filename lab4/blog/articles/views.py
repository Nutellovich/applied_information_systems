from django.shortcuts import render
from django.http import Http404
from .models import Article


def home(request):
    return render(request, 'archive.html', {
        'posts': Article.objects.all()
    })


# функция для отображения одной статьи по id
def get_article(request, article_id):
    try:
        # пытаемся найти статью по id
        post = Article.objects.get(id=article_id)

        # если нашли — передаём в шаблон article.html
        return render(request, 'article.html', {'post': post})

    except Article.DoesNotExist:
        # если статьи нет — вызываем ошибку 404
        raise Http404

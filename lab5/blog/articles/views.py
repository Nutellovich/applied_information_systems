from django.shortcuts import render, redirect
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


# функция для отображения всех статей
def archive(request):
    posts = Article.objects.all()
    return render(request, 'archive.html', {'posts': posts})


# функция для создания новой статьи
def create_post(request):
    # проверяем, что пользователь авторизован
    if request.user.is_anonymous:
        raise Http404

    # если форма была отправлена
    if request.method == "POST":
        form = {
            'title': request.POST.get("title", ""),
            'text': request.POST.get("text", "")
        }

        # проверка, что поля не пустые
        if form["title"] and form["text"]:

            # проверка уникальности заголовка
            if Article.objects.filter(title=form["title"]).exists():
                form["errors"] = "Статья с таким названием уже существует"
                return render(request, 'create_post.html', {'form': form})

            # создаём новую статью
            article = Article.objects.create(
                title=form["title"],
                text=form["text"],
                author=request.user
            )

            # переходим на страницу новой статьи
            return redirect('get_article', article_id=article.id)

        else:
            # если какое-то поле не заполнено
            form["errors"] = "Не все поля заполнены"
            return render(request, 'create_post.html', {'form': form})

    # если страница открыта первый раз
    return render(request, 'create_post.html', {})

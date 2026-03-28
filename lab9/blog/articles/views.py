from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.http import require_POST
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
        return render(request, 'need_login.html')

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


def register(request):
    # проверяем, каким методом отправлен запрос
    if request.method == "POST":

        # получаем данные из формы
        form = {
            'username': request.POST.get("username", ""),  # логин
            'email': request.POST.get("email", ""),        # email
            'password': request.POST.get("password", "")   # пароль
        }

        # проверка: заполнены ли обязательные поля
        if form["username"] and form["password"]:

            # проверяем, существует ли уже пользователь с таким логином
            if User.objects.filter(username=form["username"]).exists():
                # если существует — возвращаем форму с ошибкой
                form["errors"] = "Пользователь с таким именем уже существует"
                return render(request, 'register.html', {'form': form})

            # если всё ок — создаём нового пользователя
            User.objects.create_user(
                username=form["username"],
                email=form["email"],
                password=form["password"]
            )

            # после успешной регистрации логинем и перенаправляем на главную страницу
            user = authenticate(username=form["username"], password=form["password"])
            login(request, user)
            return redirect('home')

        else:
            # если поля не заполнены — показываем ошибку
            form["errors"] = "Не все поля заполнены"
            return render(request, 'register.html', {'form': form})

    # если запрос GET (первый заход на страницу) — просто показываем форму
    return render(request, 'register.html', {})


def login_view(request):
    # проверяем метод запроса
    if request.method == "POST":

        # получаем данные из формы
        username = request.POST.get("username", "")  # логин
        password = request.POST.get("password", "")  # пароль

        # проверяем, что поля не пустые
        if username and password:

            # проверяем, существует ли пользователь с такими данными
            user = authenticate(username=username, password=password)

            # если пользователь найден (логин и пароль верные)
            if user is not None:
                # выполняем вход пользователя в систему
                login(request, user)

                # перенаправляем на главную страницу
                return redirect('home')

            else:
                # если логин или пароль неверны — возвращаем ошибку
                return render(request, 'login.html', {
                    'error': "Неверный логин или пароль"
                })

        # если одно из полей пустое — показываем ошибку
        return render(request, 'login.html', {
            'error': "Заполните все поля"
        })

    # если метод GET (первый заход на страницу) — просто показываем форму
    return render(request, 'login.html', {})


# функция для выхода из системы
@require_POST
def logout_view(request):
    logout(request)
    return redirect('home')

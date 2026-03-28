
# Это операция испортирования функции render, которая позволяет отображать HTML-шаблоны
from django.shortcuts import render

# импортируем класс HttpResponse для отправки ответа пользователю
from django.http import HttpResponse

# функция-представление (view)
# request — это запрос от пользователя (браузера)
def home(request):
    return render(request, 'static_handler.html', {})
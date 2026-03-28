from django.contrib import admin
from django.urls import path
from articles import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    # страница конкретной статьи
    # <int:article_id> — сюда передаётся id статьи из URL
    path('article/<int:article_id>/', views.get_article, name='get_article'),
]

from django.urls import path

from .views import main_page,category_detail

urlpatterns=[
    path('main/',main_page,name='main-page')
]
from django.urls import path

from .views import main_page,movie_detail

urlpatterns = [
    path('main/',main_page,name='main_page'),
    path('movie/<int:pk>/', movie_detail, name='movie_detail'),
    path('category/<str:slug>/', category_detail, name='category_detail'),
]


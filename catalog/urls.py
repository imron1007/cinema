from django.urls import path
from . import views
from .views import category_detail,add_category,add_genre,login,register,true

urlpatterns = [
    path('main/', views.MainPageView.as_view(), name='main_page'),
    path('movie/<int:pk>/',views.MovieDetailView.as_view() , name='movie_detail'),
    path('category/<str:slug>/', category_detail, name='category_detail'),
    path("add-movie/", views.MovieCreateView.as_view(), name="add_movie"),
    path('add_category/',add_category,name="add_category"),
    path('add_genre/',add_genre,name='add_genre'),
    path('login/',login,name="login"),
    path('register/',register,name="register"),
    path('true/',true,name='true'),
    path("movie/<int:pk>/edit/", views.UpdateViewView.as_view(), name="change_movie"),
    path('delete/<int:pk>/',views.DeleteVieww.as_view(),name='delete')
]
from django.urls import path,include
# # from api.views import movie_list,genre_views,category_list,movie_detail
from .views import (
    MovieList, MovieDetail,
    CategoryList, CategoryDetail,
    GenreList, GenreDetail,
)


# urlpatterns = [
#     path("auth/", include("api.auth.urls")),
#     # path('movies/', views.movie_list),
#     # path('genres/',views.genre_views),
#     # path('category',views.category_list),
#     # path('movies/<int:pk>/',views.movie_detail),
#     path('',include('api.yasg')),
#     path('list_cinema/', Cinema.as_view()),
#     path('list_cinema/<int:pk>/',CinemaDetail.as_view()),
#     path('category',CategoryCrud.as_view()),
# ]
# #  Cinema,CinemaDetail,CategoryCrud,


urlpatterns = [
    path('movies/', MovieList.as_view()),
    path('movies/<int:pk>/', MovieDetail.as_view()),
    path("auth/", include("api.auth.urls")),
    path('categories/', CategoryList.as_view()),
    path('categories/<int:pk>/', CategoryDetail.as_view()),
    path('genres/', GenreList.as_view()),
    path('genres/<int:pk>/', GenreDetail.as_view()),
]
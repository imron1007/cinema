from django.shortcuts import render
from catalog.models import Movie,Genre,Category
from api.serializer import MovieModelSerializer,CategoryModelSerializer,GenreModelSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import generics
from .serializer import MovieCreateSerializer,MovieModelSerializer,MovieDetailSerializer

class MovieList(generics.ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieModelSerializer

    def get_serializer_class(self):
        print(self.request.method)
        if self.request.method == "POST":
            return MovieCreateSerializer
        return MovieModelSerializer



class MovieDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieModelSerializer
    def get_serializer_class(self):
        if self.request.method == "GET":
            return MovieDetailSerializer
        return MovieModelSerializer
    


class CategoryList(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryModelSerializer


class CategoryDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryModelSerializer


class GenreList(generics.ListCreateAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreModelSerializer


class GenreDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreModelSerializer
from django.shortcuts import get_object_or_404, render

from .models import Category,Movie,Genre

# Create your views here.
def main_page(request):
    categories = Category.objects.all()
    genres = Genre.objects.all()
    movies = Movie.objects.all()
    context = {
        'categories':categories,
        'movies':movies,
        'genres':genres
    }
    return render(request,'index.html',context=context)

def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    return render(request, 'movie_detail.html', context={'movie': movie})

def category_detail(request,slug):
    category=get_object_or_404(Category,slug=slug)
    return render(request,'movie_detail.html',context={'category':category})
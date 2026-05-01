from django.shortcuts import render
from django.shortcuts import render, get_object_or_404,redirect
from django.core.paginator import Paginator
from django.views.generic import TemplateView, DetailView, CreateView, UpdateView,  DeleteView
from .forms import MovieForm
from django.urls import reverse_lazy
from datetime import datetime


from .models import Category,Genre,Movie

class MainPageView(TemplateView):
    template_name = "index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["genres"] = Genre.objects.all()
        context["movies"] = Movie.objects.all()
        context["categories"] = Category.objects.all()
        return context
    

class MovieDetailView(DetailView):
    model = Movie
    template_name = 'movie_detail.html'
    context_object_name = 'movie'




def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)

    # Получаем фильмы только этой категории
    movies = Movie.objects.filter(category=category)
    
    # Поиск по названию внутри категории
    query = request.GET.get('q')
    if query:
        movies = movies.filter(name__icontains=query)  # фильтруем текущий queryset

    # Пагинация
    page_number = request.GET.get('page', 1)
    paginator = Paginator(movies, 2)  # показываем 3 фильма на страницу
    page_obj = paginator.get_page(page_number)

    context = {
        'category': category,
        'movies': page_obj,  # передаем страницу с фильмами
        'query': query,
    }
    return render(request, 'category_detail.html', context) 


class MovieCreateView(CreateView):
    template_name = "add_movie.html"
    form_class = MovieForm
    model = Movie
    success_url = reverse_lazy('main_page')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["genres"] = Genre.objects.all()
        context["categories"] = Category.objects.all()
        return context
    

class UpdateViewView(UpdateView):
    template_name = "change_movie.html"
    model = Movie  
    success_url = reverse_lazy('main_page')
    fields = [
        'name', 'description', 'category', 'country', 'directed_by',
        'age_rating', 'raiting', 'image', 'trailir_video', 'genre',
        # 'is_published',
    ]
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        movie = self.object  

        context["genres"] = Genre.objects.all()
        context["movies"] = Movie.objects.all()
        context["categories"] = Category.objects.all()
        context["movie_genre_ids"] = set(movie.genre.values_list("id", flat=True))
        context["is_edit"] = True

        return context


class DeleteVieww(DeleteView):
    model = Movie
    template_name = "delete_movie.html"
    success_url = reverse_lazy("main_page")

# def delete(request,pk):
#     movie = get_object_or_404(Movie, pk=pk)
#     movie.delete()
#     return redirect("main_page")


def add_category(request):
    if request.method == "POST":
        name = request.POST.get("name")
        slug = request.POST.get("slug")
        Category.objects.create(name=name, slug=slug)
        return redirect("main_page")
    return render(request, "add_category.html")

def add_genre(request):
    if request.method == "POST":
        name = request.POST.get("name")
        Genre.objects.create(name=name)
        return redirect("main_page")
    return render(request, "add_genre.html")

def login(request):
    if request.method == 'POST':
        name = request.POST.get("name")
        pasword = request.POST.get("pasword")
    return render(request,"login.html")
def true(request):
    return render(request,"true.html")

def register(request):
    if request.method == 'POST':
        name = request.POST.get("name")
        pasword = request.POST.get("pasword")
        pasword1 = request.POST.get("pasword1")
        return redirect("true.html")
    return render(request,"register.html")
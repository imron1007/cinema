from django.contrib import admin
from django.utils.safestring import mark_safe
# Register your models here.
from .models import Category,Movie,Genre,MovieImage  


class MovieInline(admin.TabularInline):
    model = Movie
    extra = 0
     
class MovieImageInline(admin.TabularInline):
    model = MovieImage
    extra = 0

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    inlines = [MovieInline]
    list_display = ['id','name','slug','count_movies']
    search_fields = ['name',]
    ordering = ['id']
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    search_fields = ['name']
    list_filter = ['category']
    list_display = ['name','created_date','country','raiting','get_image']
    list_display_links = ['name',]
    list_filter = ['category','genres']
    inlines = (MovieImageInline,)
    exclude = ("category",)
    filter_horizontal = ("genres",)

    @admin.display(description='Иображение')
    def get_image(self,movie):
        return mark_safe(f'<img src={movie.image.url if movie.image else "-"}width="150px" />')

    

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    pass
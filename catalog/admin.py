from django.contrib import admin

# Register your models here.
from .models import Category,Movie,Genre
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    pass
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    pass
@admin.register(Genre)
class Janr_Admin(admin.ModelAdmin):
    pass

    
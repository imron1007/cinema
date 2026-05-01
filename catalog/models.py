from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(verbose_name='Название категории',max_length=30,unique=True)
    slug = models.SlugField(verbose_name='Слаг',max_length=40,unique=True)

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
    
    def __str__(self):
        return f"{self.name}"
    @property
    def count_movies(self):
        return self.movies.all().count()


class Movie(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="movies",
        blank=True,
        null=True
    )
    name = models.CharField(
        verbose_name='Название',
        max_length=250
    )
    description = models.TextField(
        verbose_name='Описание',
    )
    created_date = models.DateField(
        verbose_name='Дата создание',
        auto_now_add=True
    )
    country = models.CharField(
        verbose_name='Страна',
        max_length=100,
    )
    directed_by = models.CharField(
        verbose_name='Режисер',
        max_length=15, 
    )
    age_rating = models.CharField(
        verbose_name='Возраст',
        max_length=10,
    )
    raiting = models.PositiveIntegerField(
        verbose_name="Рейтинг",
        default=5
    )
    image = models.ImageField(
        verbose_name='Картинка',
        upload_to='movie/images/',
        blank=True,
        null=True
    )
    trailir_video = models.FileField(
        verbose_name='Видео Трейлер',
        upload_to='movie/videos/',
        blank=True,
        null=True
    )
    genres = models.ManyToManyField(
        'Genre',
        related_name='movies',
    )
    is_published = models.BooleanField(
        default=True
    )

    class Meta:
        verbose_name = 'Фильм'
        verbose_name_plural = 'Фильмы'
    
    def __str__(self):
        return self.name


class MovieImage(models.Model):
    image = models.ImageField(
        verbose_name='Картинка',
        upload_to='movie/images/'
    )
    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE,
        related_name='images'
    )
    
    class Meta:
        verbose_name = 'Изображение фильма'
        verbose_name_plural = 'Изображения фильма'
    
    def __str__(self):
        return f"Изображение для фильма: {self.movie.name}"



class Genre(models.Model):
    name = models.CharField(
        verbose_name='Название',
        max_length=200,
    )

    class Meta:
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанры'
    
    def __str__(self):
        return f"{self.name}"
    




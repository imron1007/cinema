from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(verbose_name = "Название категории", max_length = 30, unique = True)
    slug = models.SlugField(verbose_name = "Слаг категории", max_length = 40, unique = True)

    

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
    
    def __str__(self):
        return f"{self.name}"
    
class Movie(models.Model):
    category=models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="movies",
    )
    name =models.TextField(
        verbose_name='Описание',
        blank=True,
        null=True
    )
    created_date=models.DateTimeField(
        verbose_name='Дата создание',
    )
    country=models.CharField(
        verbose_name='Страна',
        blank=True,
        null=True
    )
    directed_by=models.CharField(
        verbose_name='Режисер'
    )
    age_rating=models.CharField(
        verbose_name='Возраст',
        blank=True,
        null=True
    )
    raiting=models.PositiveBigIntegerField(
        verbose_name='Рейтинг',
        default=5
    )
    image=models.ImageField(
        verbose_name='Картинка',
        upload_to='movie/images/',
    )
    trailir_video=models.FileField(
        verbose_name='Видео трейлер',
        upload_to='movie/videos/',
        blank=True,
        null=True
    )
    genre=models.ManyToManyField(
        'Genre',
        blank=True,
        related_name='movies'
    )
    class Meta:
       verbose_name = 'Фильм'
       verbose_name_plural = 'Фильмы'
    def __str__(self):
        return self.name
    

class Genre(models.Model):
    name=models.CharField(
       verbose_name='Название',
       max_length=200,
    )

    class Meta:
       verbose_name='Жанр'
       verbose_name_plural ='Жанр'

    def __str__(self):
        return f"{self.name}"   

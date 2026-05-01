import os
from django.db.models.signals import post_delete,post_save
from django.dispatch import receiver

from .models import Movie

@receiver(post_delete,sender=Movie)
def delete_movie_files(sender, instance, **kwargs):
    if instance.image:
        if os.path.isfile(instance.image.path):
            os.remove(instance.image.path)
    # if instance.trailer_video:
    #     if os.path.isfile(instance.trailer_video.path):
    #         os.remove(instance.trailer_video.path)


@receiver(post_save,sender=Movie)
def save_and(sender,instance,**kwargs):
    if instance.name:
        print("вы успешно сохранили фильм")
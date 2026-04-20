import os

from django.conf import settings

from .text import slugify_email


def get_user_image_path(instance, filename):
    user_email = slugify_email(instance.email)
    filename = f"{user_email}{os.path.splitext(filename)[1]}"
    file_path = f"accounts/{user_email}/{filename}"
    full_path = os.path.join(settings.MEDIA_ROOT, file_path)

    if os.path.isfile(full_path):
        os.remove(full_path)
    return file_path


def get_artist_image_path(instance, filename):
    filename = f"{instance.slug}{os.path.splitext(filename)[1]}"
    file_path = f"artists/{instance.slug}/{filename}"
    full_path = os.path.join(settings.MEDIA_ROOT, file_path)

    if os.path.exists(full_path):
        os.remove(full_path)
    return file_path


def get_music_image_and_audio_path(instance, filename):
    filename = f"{instance.artist.slug}-{instance.slug}{os.path.splitext(filename)[1]}"
    file_path = f"artists/{instance.artist.slug}/musics/{instance.slug}/{filename}"
    full_path = os.path.join(settings.MEDIA_ROOT, file_path)

    if os.path.exists(full_path):
        os.remove(full_path)
    return file_path

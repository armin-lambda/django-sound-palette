import os

from django.db import models
from django.urls import reverse
from django.core.validators import FileExtensionValidator

from utils.paths import get_artist_image_path


class Artist(models.Model):
    name = models.CharField(
        max_length=50,
        unique=True,
        error_messages={
            'unique': 'This name already exists.',
        },
    )
    slug = models.SlugField(
        max_length=50,
        unique=True,
        error_messages={
            'unique': 'This slug already exists.',
        },
    )
    image = models.ImageField(
        blank=True,
        null=True,
        upload_to=get_artist_image_path,
        validators=[
            FileExtensionValidator(
                allowed_extensions=['png', 'jpg', 'jpeg'],
                message='Only .png/.jpg/.jpeg files.',
            ),
        ],
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('artists:artist-detail', args=[self.slug])
    
    def get_music_list(self):
        return self.musics.all()
    
    def has_image(self):
        if not self.image or os.path.exists(self.image.path) == False:
            return False
        return True

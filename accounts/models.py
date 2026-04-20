import os

from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.core.validators import FileExtensionValidator
from django.db import models

from utils.paths import get_user_image_path
from utils.text import slugify_email
from .managers import CustomUserManager


class CustomUser(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(
        max_length=100,
        unique=True,
        error_messages={
            'unique': 'This email already exists.',
        },
    )
    slugged_email = models.SlugField(
        max_length=100,
        unique=True,
        error_messages={
            'unique': 'This slugged email already exists.'
        },
    )
    image = models.ImageField(
        blank=True,
        null=True,
        upload_to=get_user_image_path,
        validators=[
            FileExtensionValidator(
                allowed_extensions=['png', 'jpg', 'jpeg'],
                message='Only .png/.jpg/.jpeg files.',
            ),
        ],
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ['-created_at']

    def __str__(self):
        return self.email

    def save(self, *args, **kwargs):
        if not self.slugged_email and self.email:
            self.slugged_email = slugify_email(self.email)
        super().save(*args, **kwargs)

    def has_image(self):
        if not self.image or os.path.exists(self.image.path) == False:
            return False
        return True

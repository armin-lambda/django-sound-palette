from django.contrib import admin

from .models import Genre, Music


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'created_at']
    list_filter = ['created_at']
    prepopulated_fields = {'slug': ['name']}
    search_fields = ['name', 'slug']


@admin.register(Music)
class MusicAdmin(admin.ModelAdmin):
    list_display = ['id', 'artist', 'name', 'created_at', 'updated_at']
    list_filter = ['artist', 'name', 'created_at', 'updated_at']
    prepopulated_fields = {'slug': ['name']}
    search_fields = ['name', 'slug']
    ordering = ['name']

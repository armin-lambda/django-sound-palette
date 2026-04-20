from django.shortcuts import render, get_object_or_404
from django.views import View
from django.db.models import Q

from utils.pagination import get_pagination_context
from .models import Genre, Music


class MusicListView(View):
    template_name = 'musics/music_list.html'

    def get(self, request):
        genres = Genre.objects.all()
        musics = Music.objects.all()

        if request.GET.get('genre'):
            genre = request.GET['genre']
            musics = musics.filter(genres__slug=genre)
        
        if request.GET.get('search'):
            search = request.GET['search']
            musics = musics.filter(
                Q(name__icontains=search) |
                Q(slug__icontains=search)
            )

        return render(request, self.template_name, {
            'new_musics': Music.objects.order_by('-created_at')[:20],
            'genres': genres,
            'page_obj': get_pagination_context(request, musics, 20),
        })


class MusicDetailView(View):
    template_name = 'musics/music_detail.html'

    def get(self, request, **kwargs):
        music = get_object_or_404(Music, slug=kwargs['slug'], pk=kwargs['pk'])
        return render(request, self.template_name, {'music': music})

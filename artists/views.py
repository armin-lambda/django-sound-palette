from django.shortcuts import render, get_object_or_404
from django.views import View
from django.db.models import Q

from utils.pagination import get_pagination_context
from .models import Artist


class ArtistListView(View):
    template_name = 'artists/artist_list.html'

    def get(self, request):
        artists = Artist.objects.all()

        if request.GET.get('search'):
            search = request.GET['search']
            artists = artists.filter(
                Q(name__icontains=search) |
                Q(slug__icontains=search)
            )

        return render(request, self.template_name, {
            'page_obj': get_pagination_context(request, artists, 20),
        })


class ArtistDetailView(View):
    template_name = 'artists/artist_detail.html'

    def get(self, request, **kwargs):
        artist = get_object_or_404(Artist, slug=kwargs['slug'])
        musics = artist.musics.all()

        if request.GET.get('search'):
            search = request.GET['search']
            musics = musics.filter(
                Q(name__icontains=search) |
                Q(slug__icontains=search)
            )

        return render(request, self.template_name, {
            'artist': artist,
            'page_obj': get_pagination_context(request, musics, 20),
        })

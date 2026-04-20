from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings
from django.shortcuts import render
from django.views import View

from artists.models import Artist
from musics.models import Music


class HomeView(View):
    template_name = 'home/index.html'

    def get(self, request):
        return render(request, self.template_name, {
            'music_list': Music.objects.all()[:20],
            'artist_list': Artist.objects.all()[:20],
        })


urlpatterns = [
    # Django admin panel
    path('admin/', admin.site.urls),

    # Home page
    path('', HomeView.as_view(), name='home'),

    # Local apps
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('artists/', include('artists.urls', namespace='artists')),
    path('musics/', include('musics.urls', namespace='musics')),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

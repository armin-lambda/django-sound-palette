from django.urls import path

from . import views


app_name = 'musics'
urlpatterns = [
    path('', views.MusicListView.as_view(), name='music-list'),
    path('<slug:slug>/<int:pk>/', views.MusicDetailView.as_view(), name='music-detail'),
]

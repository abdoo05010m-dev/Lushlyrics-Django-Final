# main/urls.py

from django.urls import path
from . import views



urlpatterns = [
    path("", views.default, name='default'),
    path("signup/", views.signup, name="signup"),  
    path("playlist/", views.playlist, name='your_playlists'),
    path("search/", views.search, name='search_page'),
    

]


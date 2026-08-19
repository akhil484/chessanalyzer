# base/urls.py
from django.urls import path
from .views import analyze_game_view, home

urlpatterns = [
    path("", home, name="home"),
    path("analyze/", analyze_game_view, name="analyze_game"),
]
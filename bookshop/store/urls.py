from django.urls import path
from . import views

app_name = "store"

urlpatterns = [
    path('', views.home, name='home'),
    path("genre/<slug:slug>/", views.genre_detail, name="genre_detail"),
]

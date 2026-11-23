from django.urls import path

from . import views

app_name = "articles"

urlpatterns = [
    path("articles/", views.liste, name="liste"),
    path("articles/<slug:slug>/", views.article, name="article"),
]

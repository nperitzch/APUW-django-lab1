from django.urls import path
from . import views

urlpatterns = [
    path("movies/", views.MovieListCreate.as_view(), name="movies-view-create"),
    path(
        "movies/<int:pk>/",
        views.MovieRetrieveUpdateDestroy.as_view(),
        name="movies-view-retrieve-update-destory"
    ),
]

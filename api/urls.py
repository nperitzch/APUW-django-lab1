from django.urls import path
from . import views

urlpatterns = [
    path("movies/", 
        views.MovieListCreate.as_view(), name="movies-view-create"),
    path(
        "movies/<int:pk>/",
        views.MovieRetrieveUpdateDestroy.as_view(), name="movies-view-retrieve-update-destory"
    ),
    path(
        "users/",
        views.UserListCreate.as_view(), name="users-view-create"
    ),
    path(
        "users/<int:pk>/",
        views.UserRetrieveUpdateDestroy.as_view(), name="users-view-retrieve-update-destroy"
    ),
    path(
        "movies/<int:movie_pk>/reviews/",
        views.MovieReviewList.as_view(), name="movie-review-view-create"
    ),
    path(
        "users/<int:user_pk>/reviews/",
        views.UserReviewList.as_view(), name="user-review-view"
    ),
    path(
        "reviews/<int:pk>/",
        views.ReviewRetrieveUpdateDestroy.as_view(), name="movie-review-view-retrieve-update-destory"
    ),
]

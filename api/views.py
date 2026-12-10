from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404

from rest_framework import generics
from rest_framework.exceptions import ValidationError

from drf_spectacular.utils import extend_schema

from .models import Movie, Review
from .serializers import MovieSerializer, ReviewSerializer, UserSerializer
from .permissions import RoleMethodPermission, IsSelfOrAdmin


User = get_user_model()
class UserListCreate(generics.ListCreateAPIView):
    """List all users (GET) or create a new user (POST)"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [RoleMethodPermission]
    resource_name = "users"


class UserRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    """Get User info (GET), Update User (PUT/PATCH), or delete User (DELETE)"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [RoleMethodPermission, IsSelfOrAdmin]
    resource_name = "users"




class MovieListCreate(generics.ListCreateAPIView):
    """List all Movies (GET) or create a new Movie (POST)"""
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [RoleMethodPermission]
    resource_name = "movies"


class MovieRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    """Get Movie info (GET), Update Movie (PUT/PATCH), or delete Movie (DELETE)"""
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [RoleMethodPermission]
    resource_name = "movies"

@extend_schema(tags=["reviews"])
class MovieReviewList(generics.ListCreateAPIView):
    """List all Reviews for Movie (GET), or create new Review for Movie (POST)"""
    serializer_class = ReviewSerializer
    permission_classes = [RoleMethodPermission]
    resource_name = "reviews"

    def get_queryset(self): # type: ignore
        movie = get_object_or_404(Movie,pk=self.kwargs["movie_pk"])
        
        return Review.objects.filter(movie=movie)
    
    def perform_create(self, serializer):
        movie = get_object_or_404(Movie, pk=self.kwargs["movie_pk"])
         
        if Review.objects.filter(movie=movie, user=self.request.user).exists():
            raise ValidationError("You have already reviewed this movie")
        
        serializer.save(movie=movie, user=self.request.user)

@extend_schema(tags=["reviews"])
class UserReviewList(generics.ListAPIView):
    """List all Reviews from User (GET)"""
    serializer_class = ReviewSerializer
    permission_classes = [RoleMethodPermission]
    resource_name = "reviews"

    def get_queryset(self): # type: ignore
        user = get_object_or_404(User, pk=self.kwargs["user_pk"])

        return Review.objects.filter(user=user)

     
class ReviewRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    """Get Review info (GET), update Review (PUT/PATCH), or delete Review (DELETE)"""
    queryset = Review.objects.all() 
    serializer_class = ReviewSerializer
    permission_classes = [RoleMethodPermission, IsSelfOrAdmin]
    resource_name = "reviews"
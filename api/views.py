from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.exceptions import ValidationError

from .models import Movie, Review
from .serializers import MovieSerializer, ReviewSerializer, UserSerializer
from .permissions import RoleMethodPermission, IsSelfOrAdmin


User = get_user_model()
class UserListCreate(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [RoleMethodPermission]
    resource_name = "users"


class UserRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [RoleMethodPermission, IsSelfOrAdmin]
    resource_name = "users"




class MovieListCreate(generics.ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [RoleMethodPermission]
    resource_name = "movies"


class MovieRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [RoleMethodPermission]
    resource_name = "movies"


class MovieReviewList(generics.ListCreateAPIView):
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

class UserReviewList(generics.ListAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [RoleMethodPermission]
    resource_name = "reviews"

    def get_queryset(self): # type: ignore
        user = get_object_or_404(User, pk=self.kwargs["user_pk"])

        return Review.objects.filter(user=user)

     
class ReviewRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all() 
    serializer_class = ReviewSerializer
    permission_classes = [RoleMethodPermission, IsSelfOrAdmin]
    resource_name = "reviews"
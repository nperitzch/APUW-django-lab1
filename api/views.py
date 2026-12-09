from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.response import Response

from .models import Movie, Review
from .serializers import MovieSerializer, ReviewSerializer
from .permissions import RoleMethodPermission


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


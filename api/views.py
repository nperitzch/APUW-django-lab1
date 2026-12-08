from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.response import Response

from .models import Movie, Review
from .serializers import MovieSerializer, ReviewSerializer

class MovieListCreate(generics.ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    
    def delete(self, request, *args, **kwargs):
        Movie.objects.all().delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class MovieRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    lookup_field = "pk"
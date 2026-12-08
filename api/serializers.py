from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Movie, Review

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'password']
    #TODO dodaj validaciju za uzera
    #TODO password bi triba bit write only


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = ['id', 'title', 'release_year', 'director', 'description']
    

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'movie', 'user', 'stars', 'liked', 'description', 'published_date']
        read_only_fields = ['movie', 'user']
        

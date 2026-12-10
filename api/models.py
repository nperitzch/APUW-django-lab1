from django.db import models
from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator

# Create your models here.

## movies
    ## create, read, update, delete
## users
    ## create, read, update, delete
## reviews
    ## create, read, update, delete

class Movie(models.Model):
    
    title = models.CharField(max_length=100)
    release_year = models.PositiveIntegerField()
    director = models.CharField(max_length=50)
    description = models.TextField(blank=True)

    def __str__(self) -> str:
        return f"{self.title}, {self.release_year}"



class Review(models.Model):

    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    stars = models.PositiveSmallIntegerField(validators=[MaxValueValidator(5), MinValueValidator(1)])
    liked = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    published_date = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "movie"], name="unique_review_per_user_movie"
            )
        ]
    
    def __str__(self) -> str:
        return f"{self.user} - {self.movie}: {self.stars} stars"

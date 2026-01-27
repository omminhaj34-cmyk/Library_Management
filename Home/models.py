from django.db import models
from django.contrib.auth import get_user_model

# Create your models here.

User = get_user_model()
class Book(models.Model):
    title=models.CharField(max_length=200)
    author=models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.title
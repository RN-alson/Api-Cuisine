from django.db import models

# Create your models here.

from apps.category.models import Category
from apps.Ingredient.models import Ingredient


class Recipe(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True,null=True)
    preparation_time = models.IntegerField(blank=True,null=True)
    cooking_time = models.IntegerField(blank=True,null=True)
    difficulty = models.IntegerField(blank=True,null=True)
    servings = models.IntegerField(blank=True,null=True)
    instructions = models.TextField(blank=True,null=True)
    thumbnail = models.ImageField(blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    ingredient = models.ManyToManyField(Ingredient)

    class  Meta:
        db_table = ''
        managed = True
        verbose_name = 'Recette'
        verbose_name_plural = 'Recettes'

def __str__(self):
    return self.title

from django.db import models

# Create your models here.

from apps.recettes.models import Recipe


class Note(models.Model):
    valeur = models.IntegerField(max_length=1)
    commentaire = models.TextField(null=True,blank=True)
    date_notation = models.DateTimeField(auto_now_add=True)
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name="note",)


    class  Meta:
        db_table = ''
        managed = True
        verbose_name = 'Note'
        verbose_name_plural = 'Notes'

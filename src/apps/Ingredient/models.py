from django.db import models

# Create your models here.

class Ingredient(models.Model):
    name = models.CharField(max_length=150)
    unite_mesure = models.CharField(max_length=50)


    class Meta:
        db_table = ''
        managed = True
        verbose_name = 'Ingedient'
        verbose_name_plural = 'Ingedients'
    
    def __str__(self):
        return self.name
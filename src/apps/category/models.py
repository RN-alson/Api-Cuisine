from django.db import models

# Create your models here.

class Category(models.Model):
    title =  models.CharField(max_length=150)
    description = models.TextField(null=True)


    class Meta:
        db_table = ''
        managed = True
        verbose_name = 'Category'
        
    
    def __str__(self):
        return self.title
    
    

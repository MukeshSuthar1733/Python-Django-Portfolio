from django.db import models

# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=25)
    email = models.EmailField(max_length=40)
    phone = models.IntegerField()
    concern = models.TextField(max_length=100)
    
    
    def __str__(self):
        return self.name
    
    
    
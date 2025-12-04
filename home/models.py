from django.db import models

# Create your models here.
class Car (models.Model):
    name= models.CharField (max_length=25)
    car_model =models.CharField(max_length=15)
    plate= models.CharField(max_length=10)
    email= models.CharField(unique=True)
    date= models.DateField (auto_now_add=True)

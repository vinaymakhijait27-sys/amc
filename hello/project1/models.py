from django.db import models

# Create your models here.

# crud

class Students(models.Model):
    #id = models.autofield()
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email =models.EmailField()
    address = models.TextField(null=True , blank=True)
    image = models.ImageField()
    file = models.FileField()

    class Product(models.Model):
        pass

class Car(models.Model):
    car_name = models.CharField(max_length=500)
    speed = models.IntegerField(default=50)

    def __str__(self) -> str:
    return self.car_name  





    


    

from django.db import models

# Create your models here.

class Product(models.Model):
    product_choices= [
        ('', 'Please select'),
        ('Desktop', 'Desktop'),
        ('All-in-One', 'All-in-One'),
        ('Laser Print', 'Laser Print'),
        ]
    
    reg_no = models.CharField(max_length=50)
    product_description =models.CharField(max_length=50, choices=product_choices)
    username = models.CharField(max_length=100)
    room_no = models.CharField(max_length=20)
    model_no = models.CharField(max_length=100)
    product_sr_no = models.CharField(max_length=100)
    make = models.CharField(max_length=100)  # brand
    date_of_purchasing = models.DateField()
    property_no = models.CharField(max_length=100)
    dt_start_amc = models.DateField()
    dt_exp_amc = models.DateField()
    mac_address = models.CharField(max_length=100)
    edr_id = models.CharField(max_length=100)
    remarks = models.CharField(max_length=700)

    def __str__(self):
        return f"{self.product_description} - {self.username}"


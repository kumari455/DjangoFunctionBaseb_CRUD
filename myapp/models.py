from django.db import models

# Create your models here.
class Product(models.Model):
    image=models.ImageField(upload_to='products/',blank=True,default='')
    product=models.CharField(max_length=50)
    price=models.IntegerField()
    category=models.CharField(max_length=20) 

    def __str__(self):
        return self.product   
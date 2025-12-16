from django.db import models

# Create your models here.
class Product(models.Model):
    p_name = models.CharField(max_length=50)

class Customer(models.Model):
 p_name = models.CharField(max_length=50)
 fk_cat = models.ForeignKey(Product, on_delete=models.CASCADE)
from django.db import models

# Create your models here.
class MainPage(models.Model):
    name = models.CharField(max_length=200)
    desc = models.TextField()

class Menu(models.Model):
    item_name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=6, decimal_places=2)

class Contact(models.Model):
    email = models.EmailField()
    message = models.TextField()
    phone = models.IntegerField()
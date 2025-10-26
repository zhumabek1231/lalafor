from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class Category(models.Model):
     category_name = models.CharField (max_length= 50, unique= True)
     def __str__(self):
         return self.category_name

class Product(models.Model):
    produkt_name = models.CharField (max_length= 50, unique= True)
    price = models.PositiveIntegerField()
    phone_namber = PhoneNumberField()
    descripition = models.TextField ()
    product_type = models.BooleanField ()
    product_date= models.DateTimeField (auto_now_add= True)
    imeage = models.ImageField(null=True, blank=True)

    def __str__(self):
        return self.produkt_name
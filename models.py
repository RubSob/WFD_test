from django.db import models

#Salesperson
class Salesperson(models.Model):
    first_name = models.CharField(max_length= 70)
    last_name = models.CharField(max_length= 70)

    def __str__(self):
        return self.first_name


#Customer
class Customer(models.Model):
    first_name = models.CharField(max_length= 70)
    last_name = models.CharField(max_length= 70)
    phone = models.CharField(max_length=30)
    address = models.CharField(max_length=70)
    city = models.CharField(max_length= 70)
    country = models.CharField(max_length= 70)

    def __str__(self):
        return self.first_name


# Car
class Car(models.Model):
    make = models.CharField(max_length= 70)
    model = models.CharField(max_length= 70)
    year = models.IntegerField()
    colour = models.CharField(max_length= 70)
    for_sale = models.BooleanField(default=True)

    def __str__(self):
        return self.make



# Mechanic
class Mechanic(models.Model):
    first_name = models.CharField(max_length= 70)
    last_name = models.CharField(max_length= 70)

    def __str__(self):
        return self.first_name


# Service
class Service(models.Model):
    name = models.CharField(max_length=100)
    rate = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return self.name



# Parts
class Parts(models.Model):
    part_number = models.CharField(max_length= 70)
    description = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return self.part_number


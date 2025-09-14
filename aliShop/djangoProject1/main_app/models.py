from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=100)
    price = models.IntegerField()
    quantity = models.IntegerField()
    sells = models.IntegerField(default=0)
    def __str__(self):
        return self.title

class Customer(models.Model):
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=11)
    email = models.EmailField()
    def __str__(self):
        return self.name


class Order(models.Model):
    products = models.ManyToManyField(Product)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders')
    state = models.CharField(max_length=4, default='cart')
    created = models.DateTimeField(auto_now_add=True)


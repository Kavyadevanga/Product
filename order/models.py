from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100)
    rate = models.IntegerField()
    quantity = models.IntegerField()

    def __str__(self):
        return self.name

class ProductCategory(models.Model):
    name = models.CharField(max_length=50)
    product_name = models.ManyToManyField(Product)

    def __str__(self):
        return self.name

class Order(models.Model):
    category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id} - {self.category.name}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    rate = models.IntegerField()

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"
    
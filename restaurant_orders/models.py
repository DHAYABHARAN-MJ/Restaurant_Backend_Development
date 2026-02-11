from django.db import models
from menu_management.models import MenuItem,BaseModelMixin

class Customer(BaseModelMixin):
    name = models.CharField(max_length=150,null=False)
    phone_number = models.CharField(max_length=20,null=False)
    email = models.CharField(max_length=150,null=True,blank=True)
    created_on = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name

class Order(BaseModelMixin):
    customer = models.ForeignKey(Customer,on_delete=models.SET_NULL,null=True,related_name="orders")
    order_date = models.DateTimeField(auto_now_add=True)
    is_completed = models.BooleanField(default=False)
    total_amount = models.IntegerField()
    menu_items = models.ManyToManyField(MenuItem)
    def __str__(self):
        return str(self.id)
    

class Payment(BaseModelMixin):
    order = models.ForeignKey(Order,on_delete=models.SET_NULL,null=True,related_name="payments")
    payment_method = models.CharField(max_length=50)
    is_paid = models.BooleanField(default=False)
    payment_method = models.DateField(null=True)
    def __str__(self):
        return str(self.id)

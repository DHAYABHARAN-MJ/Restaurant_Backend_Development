from django.contrib import admin
from restaurant_orders.models import Customer, Order, Payment
# Register your models here.
admin.site.register(Customer)
admin.site.register(Order)
admin.site.register(Payment)

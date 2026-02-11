from rest_framework import serializers
from restaurant_orders.models import Customer, Order, Payment

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ["name","phone_number","email","created_on"]

class OrderSerializer(serializers.ModelSerializer):
    customer = serializers.SerializerMethodField()
    menu_items = serializers.SerializerMethodField()
    class Meta:
        model = Order
        fields = ["customer","order_date","is_completed","total_amount","menu_items"]
    def get_customer(self,obj):
        return {"name":obj.customer.name,
                "phone_number": obj.customer.phone_number,
                "email": obj.customer.email,
                "created_on":obj.customer.created_on
                }
    def get_menu_items(self,obj):
        menu_items = obj.menu_items.all()
        menuList = []
        for m in menu_items:
            menuDict = {
                "name":m.name,
                "price":m.price,
                "categories":[
                    {
                        "name":c.name,
                        "is_available":c.is_active
                    }
                    for c in m.categories.all()
                ]
            }
            menuList.append(menuDict)
        return menuList
    
class PaymentSerializer(serializers.ModelSerializer):
    order = serializers.SerializerMethodField()

    class Meta:
        model = Payment
        fields = ["order","payment_method","is_paid","payment_method"]
    
    def get_order(self,obj):
        return {
            "customer_name":obj.order.customer.name,
            "customer_phone_number": obj.order.customer.phone_number,
            "order_date": obj.order.order_date,
            "is_completed": obj.order.is_completed,
            "total_amount": obj.order.total_amount
        }
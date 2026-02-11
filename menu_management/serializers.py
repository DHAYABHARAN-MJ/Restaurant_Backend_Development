from rest_framework import serializers
from menu_management.models import Restaurant, Category, MenuItem

class RestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = ["name", "address", "contact_number","is_open"]

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["name","description","is_active"]

class RestaurantNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = ["name"]
        
class MenuItemSerializer(serializers.ModelSerializer):
    restaurant = serializers.SerializerMethodField()
    categories = serializers.SerializerMethodField()
    class Meta:
        model = MenuItem
        fields = ["name","price","description","is_available","categories","restaurant"]

    def get_restaurant(self,obj):
        return {"name":obj.restaurant.name,
                "status":obj.restaurant.is_open,
                "address": obj.restaurant.address,
                "contact_number": obj.restaurant.contact_number,
                "created_on":obj.restaurant.created_on
                }
    
    def get_categories(self,obj):
        category = obj.categories.all()
        categoryList = []
        for s in category:
            categoryDict = {
                "name":s.name,
                "is_active":s.is_active
                
            }
            categoryList.append(categoryDict)
        return categoryList

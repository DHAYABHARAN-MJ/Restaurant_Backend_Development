from django.shortcuts import render,redirect
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from . models import Restaurant,Category, MenuItem
from menu_management.serializers import RestaurantSerializer,CategorySerializer,MenuItemSerializer,RestaurantNameSerializer

class GetRestaurantDetails(APIView):
            # fields = ["name", "address", "contact_number","is_open"]
    def get(self,request):
        is_open = request.query_params.get("is_open")
        name = request.query_params.get("name")
        address = request.query_params.get("address")
        number = request.query_params.get("number")
        restaurants = Restaurant.objects.all()
        if is_open is not None:
            restaurants = restaurants.filter(is_open=is_open)
        if name is not None:
            restaurants = restaurants.filter(name__icontains=name)
        if number is not None:
            restaurants = restaurants.filter(contact_number=number)
        serializer = RestaurantSerializer(restaurants,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        data = request.data
        is_open = data["is_open"]
        name = data["name"]
        restaurants = Restaurant.objects.filter(is_open=is_open, name__icontains = name)
        serializer = RestaurantSerializer(restaurants,many=True)
        return Response(serializer.data)

class GetRestaurant(APIView):
    def get(self,request):
        id = request.query_params.get("id")
        restaurant = Restaurant.objects.filter(id = id)
        serializer = RestaurantNameSerializer(restaurant,many=True)
        return Response(serializer.data)

class DeleteRestaturantID(APIView):
    def delete(self,request,id):
        restaurant = Restaurant.objects.filter(id=id)
        restaurant.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class DeleteRestaurantName(APIView):
    def delete(self,request,name):
        restaurant = Restaurant.objects.filter(name__icontains=name)
        restaurant.delete()
        return Response("deleted")

class GetCategoryDetails(APIView):

    def get(self,request):
        name = request.query_params.get("name")
        categories = Category.objects.filter(name__icontains=name)
        serializer = CategorySerializer(categories,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        data = request.data
        name = data["name"]
        is_active = data["is_active"]
        categories = Category.objects.filter(name__icontains = name, is_active=is_active)
        serializer = CategorySerializer(categories,many=True)
        return Response(serializer.data)
    
class GetMenuItemDetails(APIView):
    
    def get(self,request):
        # name = request.query_params.get("restaurant_name")
        # menuItems = MenuItem.objects.filter(restaurant__name__icontains=name)
        menuItems = MenuItem.objects.all()
        serializer = MenuItemSerializer(menuItems,many = True)
        return Response(serializer.data)

    def post(self,request):
        data = request.data
        name = data["name"]
        restaurant_name = data["restaurant_name"]
        menuItems = MenuItem.objects.filter(name__icontains= name,restaurant__name__icontains=restaurant_name)
        serializer = MenuItemSerializer(menuItems,many = True)
        return Response(serializer.data)

class CreateRestaurant(APIView):
    def post(self,request):
        restaurant = RestaurantSerializer(data=request.data)
        if restaurant.is_valid():
            restaurant.save()
            return Response(restaurant.data,status=status.HTTP_201_CREATED)
        return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)
    
class CreateCategory(APIView):
    def post(self,request):
        category =  CategorySerializer(data=request.data)
        if category.is_valid():
            category.save()
            return Response(category.data,status=status.HTTP_201_CREATED)
        return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)

class UpdateRestaurant(APIView):
    def put(self,request,id):
        restaurant = Restaurant.objects.get(id=id)
        restaurant = RestaurantSerializer(restaurant,data=request.data)
        if restaurant.is_valid():
            restaurant.save()
            return Response(restaurant.data,status=status.HTTP_202_ACCEPTED)
        return Response(status=status.HTTP_400_BAD_REQUEST)

class UpdateCategory(APIView):
    def patch(self,request,id):
        category = Category.objects.get(id=id)
        category = CategorySerializer(category,data = request.data,partial = True)
        if category.is_valid():
            category.save()
            return Response(category.data,status=status.HTTP_202_ACCEPTED)
        return Response(status=status.HTTP_406_NOT_ACCEPTABLE)

class CreateMenuItem(APIView):
    def post(self,request):
        data = request.data
        for items in data:
            menu = {}
            menu["name"] = items["name"]
            menu["price"] = items["price"]
            menu["description"] = items["description"]
            menu["is_available"] = items["is_available"]
            menu["restaurant_id"] = items["id"]
            menuItemObj = MenuItem.objects.create(**menu)
            menuItemObj.categories.add(*items["menu"])
        return Response("Information Added!!!")

def ViewPage(request):
    restaurants = Restaurant.objects.all()
    return render(request, "menu_management/index.html", {"restaurants":restaurants})
def RestaurantForms(request):
     if request.method=="POST":
         restaurant = {
             "name":request.POST.get("name"),
             "address":request.POST.get("address"),
             "contact_number":request.POST.get("contact_number"),
             "is_open":bool(int(request.POST.get("is_open")))

         }
         Restaurant.objects.create(**restaurant)
         return redirect('viewPage')
     return render(request,"menu_management/createRestaurant.html")
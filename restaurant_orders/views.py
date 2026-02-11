from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from restaurant_orders.serializers import PaymentSerializer, OrderSerializer, CustomerSerializer
from restaurant_orders.models import Payment,Order,Customer
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from rest_framework import status


class GetCustomerDetails(APIView):

    def post(self,request):
        
        data = request.data
        name = data["name"]
        
        customers = Customer.objects.filter(name__icontains=name)
        serializer = CustomerSerializer(customers,many=True)
        return Response(serializer.data)
    
    def get(self,request):
        name = request.query_params.get("name")
        customers = Customer.objects.filter(name__icontains= name)
        serializer = CustomerSerializer(customers,many=True)
        return Response(serializer.data)
    
class GetOrderDetails(APIView):

    def post(self,request):
        data = request.data
        name = data["name"]
        orders = Order.objects.filter(customer__name__icontains=name)
        serializer = OrderSerializer(orders,many=True)
        return Response(serializer.data)
    
    def get(self,request):
        # customer = request.query_params.get("name")
        # orders = Order.objects.filter(customer__name__icontains=customer)
        orders = Order.objects.all()
        serializer = OrderSerializer(orders,many=True)
        return Response(serializer.data)
    
class GetPaymentDetails(APIView):

    def get(self,request):
        #order = request.query_params.get("customerName")
        payments = Payment.objects.all()
        serializer = PaymentSerializer(payments,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        data = request.data
        is_paid = data["is_paid"]
        payments = Payment.objects.filter(is_paid=is_paid)
        serializer = PaymentSerializer(payments,many=True)
        return Response(serializer.data)

#=============Retrive==========================#
class GetCustomerName(APIView):
    def get(self,request):
        id = request.query_params.get("id")
        customer = Customer.objects.get(id=id)
        customer = CustomerSerializer(customer)
        return Response(customer.data)
#=============Create============================#
class CreateCustomer(APIView):
    # def post(self,request):
    #     customer = CustomerSerializer(data = request.data)
    #     if customer.is_valid():
    #         customer.save()
    #         return Response(customer.data,status=status.HTTP_201_CREATED)
    #     return Response(status=status.HTTP_400_BAD_REQUEST)
    def post(self,request):
        data = request.data
        for items in data:
            customer = {}
            customer["name"] = items["name"]
            customer["phone_number"] = items["phone_number"]
            customer["email"] = items["email"]
            Customer.objects.create(**customer)
        return Response("data created")
#=============update(Put)====================#
class UpdateCustomerPut(APIView):                                       
    def put(self,request,id):
        customer = Customer.objects.get(id=id)
        customer = CustomerSerializer(customer,data=request.data)
        if customer.is_valid():
            customer.save()
            return Response(customer.data,status=status.HTTP_201_CREATED)
        return Response(status=status.HTTP_403_FORBIDDEN)
#==============update(Patch)==================#
class UpdateCustomerPatch(APIView):                                       
    def patch(self,request,id):
        customer = Customer.objects.get(id=id)
        customer = CustomerSerializer(customer,data=request.data,partial=True)
        if customer.is_valid():
            customer.save()
            return Response(customer.data,status=status.HTTP_201_CREATED)
        return Response(status=status.HTTP_403_FORBIDDEN)
#===============Delete=====================#
class DeleteCustomer(APIView):
    def post(self,request):
        data = request.data
        name = data["name"]
        customer = Customer.objects.filter(name__icontains=name)
        if customer.exists():
            customer.delete()
            return Response(status=status.HTTP_202_ACCEPTED)
        return Response(status=status.HTTP_404_NOT_FOUND)
    
class CreateOrder(APIView):
    def post(self,request):
        data = request.data
        for items in data:
          order = {}
          order["customer_id"] = items["id"]
          order["is_completed"] = items["is_completed"]
          order["total_amount"] = items["total_amount"]
          order_obj = Order.objects.create(**order)
          order_obj.menu_items.add(*items["menu_items"])
        return Response("data created")


class CreatePayment(APIView):
    permission_classes= [IsAuthenticated]
    authentication_classes = [TokenAuthentication]
    def post(self,request):
        
        data = request.data
        for items in data:
            payment = {}
            payment["order_id"]=items["id"]
            payment["is_paid"]=items["is_completed"]
            payment["payment_method"]=items["payment_method"]
            Payment.objects.create(**payment)
        return Response("Data added") 
    
class UpdateCustomers(APIView):
    def post(self,request):
        data = request.data
        Customer.objects.filter(id = data["id"]).update(name=data["name"])
        return Response("Updated Successfully")

class UpdateOrders(APIView):
    def post(self,request):
        data = request.data
        order = Order.objects.get(id=data["id"])
        order.is_completed = data["is_completed"]
        order.save()
        return Response("Updated Successfully")

class UpdatePayments(APIView):
    def post(self,request):
        data = request.data
        Payment.objects.filter(id=data["id"]).update(is_paid=data["is_paid"])
        return Response("Updated Successfully")
    
class DeleteCustomers(APIView):
    def post(self,request):
        data = request.data
        Customer.objects.filter(id = data["id"]).delete()
        return Response("Deleted Successfully")

class DeleteOrders(APIView):
    def post(self,request):
        data = request.data
        Order.objects.filter(id=data["id"]).delete()
        return Response("Deleted Successfully")

class DeletePayments(APIView):
    def post(self,request):
        data = request.data
        Payment.objects.filter(id=data["id"]).delete()
        return Response("Deleted Successfully")
from django.urls import path
from restaurant_orders.views import (GetPaymentDetails, GetOrderDetails, GetCustomerDetails, GetCustomerName, CreateCustomer,UpdateCustomerPut,
                                     UpdateCustomerPatch,DeleteCustomer,CreatePayment, CreateOrder,UpdateCustomers,UpdateOrders,UpdatePayments,
                                     DeleteCustomers,DeleteOrders,DeletePayments)

urlpatterns = [
    path('getCustomerDetails',GetCustomerDetails.as_view(),name="getCustomerDetails"),
    path('getOrderDetails',GetOrderDetails.as_view(),name="getOrderDetails"),
    path('getPaymentDetails',GetPaymentDetails.as_view(),name="getPaymentDetails"),
    path('getCustomerName',GetCustomerName.as_view(),name='getCustomerName'),
    path('createCustomer',CreateCustomer.as_view(),name='createCustomer'),
    path('updateFullCustomer/<uuid:id>',UpdateCustomerPut.as_view(),name='updateCustomer1'),
    path('updatePartialCustomer/<uuid:id>',UpdateCustomerPatch.as_view(),name='updateCustomer2'),
    path('DeleteCustomer/',DeleteCustomer.as_view(),name="DeleteCustomer"),
    path('CreatePayment/',CreatePayment.as_view(),name="CreatePayment"),
    path('CreateOrders',CreateOrder.as_view(),name="createOrders"),
    path('UpdateCustomers',UpdateCustomers.as_view(),name="updateCustomers"),
    path('UpdateOrders',UpdateOrders.as_view(),name="UpdateOrders"),
    path('UpdatePayments',UpdatePayments.as_view(),name="UpdatePayments"),
    path('DeleteCustomers',DeleteCustomers.as_view(),name="DeleteCustomers"),
    path('DeleteOrders',DeleteOrders.as_view(),name="DeleteOrders"),
    path('DeletePayments',DeletePayments.as_view(),name="DeletePayments"),
    
]
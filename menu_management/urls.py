from django.urls import path
from .views import( GetRestaurantDetails, GetCategoryDetails, GetMenuItemDetails,GetRestaurant,DeleteRestaturantID,
                   CreateRestaurant,DeleteRestaurantName,CreateCategory,UpdateRestaurant,UpdateCategory,CreateMenuItem,ViewPage,RestaurantForms)
urlpatterns = [
    path('getRestaurantDetails',GetRestaurantDetails.as_view(),name="getRestaurantDetails"),
    path('getCategoryDetails',GetCategoryDetails.as_view(),name='getCategoryDetails'),
    path('getMenuItemDetails',GetMenuItemDetails.as_view(),name='getMenuItemDetails'),
    path('getRestaurant',GetRestaurant.as_view(),name='getRestaurant'),
    path('DeleteRestaurant/delete_id/<uuid:id>/',DeleteRestaturantID.as_view(),name='DeleteRestaurant'),
    path('DeleteRestaurant/delete_name/<str:name>/',DeleteRestaurantName.as_view(),name='DeleteRestaurant'),
    path('CreateRestaurant',CreateRestaurant.as_view(),name='CreateRestaurant'),
    path('CreateCategory',CreateCategory.as_view(),name='CreateCategory'),
    path('UpdateRestaurant/<uuid:id>',UpdateRestaurant.as_view(),name='UpdateRestaurant'),
    path('UpdateCategory/<uuid:id>',UpdateCategory.as_view(),name="UpdateCategory"),
    path('CreateMenuItem',CreateMenuItem.as_view(),name="CreateMenuItem"),
    path('ViewPage',ViewPage,name="viewPage"),
    path('RestaurantForms',RestaurantForms,name="RestaurantForms")
    
]
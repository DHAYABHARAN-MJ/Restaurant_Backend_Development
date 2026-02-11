from django.contrib import admin
from menu_management.models import Restaurant,Category,MenuItem, BaseModelMixin

class RestaurantAdmin(admin.ModelAdmin):
    list_display = ['name','address','is_open']
    list_filter = ['is_open']
    search_fields = ["is_open","name"]

admin.site.register(Restaurant,RestaurantAdmin)
admin.site.register(Category)
admin.site.register(MenuItem)


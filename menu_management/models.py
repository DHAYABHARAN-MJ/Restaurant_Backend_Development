from django.db import models
import uuid

class BaseModelMixin(models.Model):
    id = models.UUIDField(default=uuid.uuid4,editable=False,unique=True,primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
    Updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
    
    
class Restaurant(BaseModelMixin):
    name = models.CharField(max_length=150,null=False)
    address = models.TextField()
    contact_number = models.CharField(max_length=20,null=False)
    is_open = models.BooleanField(default=True)
    created_on = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{id}========{self.name} ===== {self.contact_number}"

class Category(BaseModelMixin):
    name = models.CharField(max_length=100,null=False)
    description = models.TextField(null=True)
    is_active = models.BooleanField(default=True)
    def __str__(self):
        return self.name
    
class MenuItem(BaseModelMixin):
    name = models.CharField(max_length=150)
    price = models.IntegerField(            default=0)
    description = models.TextField(null=True,blank=True)
    is_available = models.BooleanField(default=True)
    categories = models.ManyToManyField(Category)
    restaurant = models.ForeignKey(Restaurant,on_delete=models.SET_NULL,null=True,related_name="menuItems")
    def __str__(self):
        return self.name

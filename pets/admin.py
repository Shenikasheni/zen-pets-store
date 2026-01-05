from django.contrib import admin
from .models import Product,Category,Customer,Cart,OrderDetail


# Register your models here.
class AdminProduct(admin.ModelAdmin):
    list_display=['id','name','price','category','description']
class AdminCustomer(admin.ModelAdmin):
    list_display=['id','email','name','password']
class AdminCart(admin.ModelAdmin):
    list_display=['id','email','product','image','price']
class AdminOrder(admin.ModelAdmin):
    list_display=['id','user','product_name','qty','image','price','status','ordered_date']
    


# Register your models here.
admin.site.register(Product,AdminProduct)
admin.site.register(Category)

admin.site.register(Customer,AdminCustomer)
admin.site.register(Cart,AdminCart)
admin.site.register(OrderDetail,AdminOrder)
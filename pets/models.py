from django.db import models

# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=20)
    img=models.ImageField(upload_to='category/',null=True, blank=True)
    
    def __str__(self):
        return self.name
    
    @staticmethod 
    def get_all_categories():
        return Category.objects.all()
class Customer(models.Model):
    email=models.EmailField()
    name=models.CharField(max_length=50)
    password=models.CharField(max_length=50)
    
    def register(self):
        self.save()
    def isExists(self):
        if Customer.objects.filter(email=self.email):
            return True
        else:
            return False
class Product(models.Model):
    name=models.CharField(max_length=50)
    price=models.IntegerField(default=0)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    description=models.CharField(max_length=200,default='',blank=True,null=True)
    image=models.ImageField(upload_to='uploadproducts/')
    

    
    @staticmethod
    def get_all_products():
        return Product.objects.all()
    @staticmethod
    def get_all_product_by_category_id(category_id):
        if category_id:
            return Product.objects.filter(category=category_id)
        else:
            return Product.get_all_products()
        
        
    def __str__(self):
        return self.name   
class Cart(models.Model):
    email=models.EmailField()
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    image=models.ImageField(null=True,blank=True)
    quantity=models.PositiveIntegerField(default=1)
    price=models.IntegerField(default=0)

class OrderDetail(models.Model):
    STATUS_CHOICE = (
        ('Accepted', 'Accepted'),
        ('Packed', 'Packed'),
        ('On the way', 'On the way'),
        ('Delivered', 'Delivered'),
        ('Cancel', 'Cancel'),
    )

    user = models.EmailField(default=True)
    product_name = models.CharField(max_length=200)
    image = models.ImageField(null=True, blank=True)
    qty = models.PositiveIntegerField(default=1)
    price = models.IntegerField()
    ordered_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=50, default='Pending', choices=STATUS_CHOICE)



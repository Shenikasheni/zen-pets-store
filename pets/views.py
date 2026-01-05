from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Product,Category,Customer,Cart,OrderDetail
from django.contrib import messages
from django.contrib.auth import login
from django.db.models import Q
from django.contrib.auth import authenticate, login as auth_login
from django.http import JsonResponse

# Create your views here.
def home(request):
    # return HttpResponse('hello')
    
    return render(request,'petsapp/home.html')

def blog(request):
    return render(request,'petsapp/blog.html')
def about(request):
    return render(request,'petsapp/about.html')
def service(request):
    return render(request,'petsapp/service.html')

def signup(request):
    if request.method=="GET":
        return render(request,'petsapp/signup.html')
    else:
        postData=request.POST
        email=postData.get('email')
        name=postData.get('name')
        password=postData.get('password')
        error_message=None
        value={
            'email':email,
            'name':'name',
            'password':password
        }
        customer=Customer(email=email,name=name,password=password)
        if not name:
            error_message="name required"
        elif not password:
            error_message="password required"
        elif len(password)<8:
            error_message="password must in 8 character"
        elif customer.isExists():
            error_message="Email already exits"
        if not error_message:
            messages.info(request,'Success registration')
            customer.register()
            return redirect('signup')
        else:
            data={
                'error':error_message,
                'value':value
            }
            return render(request,'petsapp/signup.html',data)
        
    #    return render(request,'petsapp/signup.html')  
def login(request):
    if request.method=="GET":
        return render(request,'petsapp/signup.html')
    else:
        email=request.POST.get('email')
        password=request.POST.get('password')
        error_message=None
        value={
            'email':email,
            'password':password
        }
        customer=Customer.objects.filter(email=email,password=password).exists()
        if customer:
            request.session['email']=email
            if Customer.objects.filter(email=email,password=password):
             return redirect('shop')
        else:
            error_message="Invalid data"
            data={
                'error':error_message,'value':value
            }
        return render(request,'petsapp/signup.html',data)
def logout(request):
    if request.session.has_key('email'):
        del request.session['email']
        return redirect('home')
    else:
        return redirect('login')
def shop(request):
        products=None
        totalitem=0
        if request.session.has_key('email'):
           email=request.session['email']
           category=Category.get_all_categories()
           customer=Customer.objects.filter(email=email)
           totalitem=len(Cart.objects.filter(email=email))
           for c in customer:
              name=c.name
              categoryID=request.GET.get('category')
              if categoryID:
               products=Product.get_all_product_by_category_id(categoryID)
              else:
                products=Product.get_all_products()
              data={}
              data['name']=name
              data['product']=products
              data['category']=category
              data['totalitem']=totalitem
              # print('you are',request.session.get('email'))
              
              return render(request,'petsapp/shop.html',data)
        else:
            return redirect('login')
def contact(request):
    return render(request,'petsapp/contact.html')
def productdetail(request, pk):
    totalitem=0
    product = Product.objects.get(pk=pk)
    item_already_in_cart = False
    
    # Check if the 'email' is in the session
    if request.session.has_key('email'):
        email = request.session.get('email')
            # Check if the product is already in the user's cart
        item_already_in_cart = Cart.objects.filter(Q(product=product.id) & Q(email=email)).exists()
        customer=Customer.objects.filter(email=email)
        totalitem=len(Cart.objects.filter(email=email))
        for c in customer:
           name=c.name
    
    # Pass the necessary data to the template
    data = {
        'product': product,
        'item_already_in_cart': item_already_in_cart,
        'name':name,
        'totalitem':totalitem
    }
    return render(request, 'petsapp/productdetail.html', data)
    # return render(request, 'petsapp/productdetail.html')
def add_cart(request):
    email=request.session['email']
    product_id=request.GET.get('proid')
    product_name=Product.objects.get(id=product_id)
    product=Product.objects.filter(id=product_id)
    for p in product:
        image=p.image
        price=p.price
        Cart(email=email,product=product_name,image=image,price=price).save()
        # return redirect(f'/productdetail/{product_id}')
        return redirect('showcart')
        
def showcart(request):
    totalitem=0
    if request.session.has_key('email'):
        email=request.session['email']
        totalitem=len(Cart.objects.filter(email=email))
        customer=Customer.objects.filter(email=email)
        for c in customer:
            name=c.name
            cart=Cart.objects.filter(email=email)
            data={
                'name':name,
                'totalitem':totalitem,
                'cart':cart
            }
            if cart:
                return render(request,'petsapp/showcart.html',data)
            else:
                pass
                # return redirect('shop')
    return render(request,'petsapp/showcart.html')
def plus_cart(request):
    if request.session.has_key('email'):
        email=request.session['email']
        product_id=request.GET['prod_id']
        cart=Cart.objects.get(Q (product=product_id) & Q(email=email))
        cart.quantity +=1
        cart.save()
        data={
            'quantity':cart.quantity
        }
        return JsonResponse(data)
def minus_cart(request):
    if request.session.has_key('email'):
        email=request.session['email']
        product_id=request.GET['prod_id']
        cart=Cart.objects.get(Q (product=product_id) & Q(email=email))
        cart.quantity -=1
        cart.save()
        data={
            'quantity':cart.quantity
        }
        return JsonResponse(data)
def remove_cart(request):
    if request.session.has_key('email'):
        email=request.session['email']
        product_id=request.GET['prod_id']
        cart=Cart.objects.filter(Q (product=product_id) & Q(email=email))
        cart.delete()
       
        return JsonResponse({'status': 'deleted'})
def checkout(request):
    if request.session.has_key('email'):
        email = request.session['email']
        name = request.POST.get('name')
        address = request.POST.get('address')
        mobile = request.POST.get('mbl')

        cart_product = Cart.objects.filter(email=email)

        for c in cart_product:
            qty = c.quantity
            price = c.price
            product_name = c.product
            image = c.image

            OrderDetail(
                user=email,
                product_name=product_name,
                image=image,
                qty=qty,
                price=price,
                
            ).save()

        # Delete all cart items after orders are placed
        cart_product.delete()

        return render(request, 'petsapp/showcart.html')
    else:
        return redirect('order')
def orders(request):
    totalitem=0
    if request.session.has_key('email'):
        email=request.session['email']    
    
        totalitem=len(Cart.objects.filter(email=email))
        customer=Customer.objects.filter(email=email)
        for c in customer:
            name=c.name
            order=OrderDetail.objects.filter(user=email)
            data={
            'order':order,
            'name':name,
            'totalitem':totalitem
             }
            
            if order:
                return render(request,'petsapp/orders.html',data)
            else:
                return render(request,'petsapp/showcart.html',data)
def search(request):
    totalitem=0
    if request.session.has_key('email'):
        email=request.session['email']    
        query=request.GET.get('query')
        search=Product.objects.filter(name__contains=query)
        category=Category.get_all_categories()
        totalitem=len(Cart.objects.filter(email=email))
        customer=Customer.objects.filter(email=email)
        for c in customer:
            name=c.name
        data={
            'name':name,
            'totalitem':totalitem,
            'search':search,
            'category':category,
            'query':query
            
        }
        return render(request,'petsapp/search.html',data)
    else:
        return redirect('login')
    
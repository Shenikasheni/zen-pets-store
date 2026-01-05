from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path('blog/',views.blog,name='blog'),
    path('about/',views.about,name='about'),
    path('service/',views.service,name='service'),
    path('signup/',views.signup,name='signup'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('shop/',views.shop,name='shop'),
    path('contact/',views.contact,name='contact'),
    path('productdetail/<int:pk>',views.productdetail,name='productdetail'),
    path('addcart/',views.add_cart,name='add_cart'),
    path('showcart/',views.showcart,name='showcart'),
    path('pluscart/',views.plus_cart,name='plus_cart'),
    path('minuscart/',views.minus_cart,name='minus_cart'),
    path('removecart/',views.remove_cart,name='remove_cart'),
    path('checkout/',views.checkout,name='checkout'),
    path('orders/',views.orders,name='orders'),
    path('search/',views.search,name='search'),
]

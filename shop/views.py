
from django.shortcuts import render, redirect
from rest_framework import generics

from .models import Product, Order
from .serializers import ProductSerializer, OrderSerializer


# Башкы бет
def home(request):
    products = Product.objects.filter(available=True)
    return render(request, 'shop/home.html', {
        'products': products
    })


# Меню
def menu_page(request):
    products = Product.objects.filter(available=True)
    return render(request, 'shop/menu.html', {
        'products': products
    })


# Заказ баракчасы
def order_page(request):
    return render(request, 'shop/order.html')


# Заказ түзүү
def create_order(request):
    if request.method == 'POST':
        Order.objects.create(
            full_name=request.POST.get('full_name'),
            address=request.POST.get('address'),
            phone=request.POST.get('phone'),
            payment_method=request.POST.get('payment_method'),
            total_price=int(request.POST.get('total_price', 0))
        )
        return render(request, 'shop/order_success.html')

    return redirect('home')


# API: бардык тамактар
class ProductListAPI(generics.ListAPIView):
    queryset = Product.objects.filter(available=True)
    serializer_class = ProductSerializer


# API: бир тамак
class ProductDetailAPI(generics.RetrieveAPIView):
    queryset = Product.objects.filter(available=True)
    serializer_class = ProductSerializer


# API: заказ жөнөтүү
class OrderCreateAPI(generics.CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

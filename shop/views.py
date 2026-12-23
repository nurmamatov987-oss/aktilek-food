
from django.shortcuts import render, redirect
from rest_framework import generics

from .models import Product, Order
from .serializers import ProductSerializer, OrderSerializer


# Тамактардын сүрөттөрү
PRODUCT_IMAGES = {
    "Чизбургер": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd",
    "Гамбургер": "https://images.unsplash.com/photo-1550547660-d9450f859349",
    "Двойной бургер": "https://images.unsplash.com/photo-1571091718767-18b5b1457add",
    "Пицца": "https://images.unsplash.com/photo-1513104890138-7c749659a591",
    "Пепперони": "https://images.unsplash.com/photo-1628840042765-356cda07504e",
    "Хот-дог": "https://images.unsplash.com/photo-1612392062798-2dba7b",
    "Фри картошка": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877",
    "Наггетс": "https://images.unsplash.com/photo-1562967914-608f82629710",
    "Тоок канаттары": "https://images.unsplash.com/photo-1527477396000-e27163b481c2",
    "Шаурма": "https://images.unsplash.com/photo-1529006557810-274b9b2fc783",
    "Донер": "https://images.unsplash.com/photo-1599487488170-d11ec9c172f0",
    "Сэндвич": "https://images.unsplash.com/photo-1528735602780-2552fd46c7af",
    "Клаб-сэндвич": "https://images.unsplash.com/photo-1553909489-cd47e0ef937f",
    "Лаваш": "https://images.unsplash.com/photo-1561651823-34feb02250e4",
    "Хот-дог сыр менен": "https://images.unsplash.com/photo-1612392062798-2dba7b",
    "Чикен бургер": "https://images.unsplash.com/photo-1606755962773-d324e0a13086",
    "Колбаса пицца": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002",
    "Сыр пицца": "https://images.unsplash.com/photo-1571407970349-bc81e7e96d47",
    "Кока-Кола": "https://images.unsplash.com/photo-1554866585-cd94860890b7",
    "Фанта": "https://images.unsplash.com/photo-1544145945-f90425340c7e",
}


def add_product_images(products):
    for product in products:
        product.photo_url = PRODUCT_IMAGES.get(
            product.name,
            "https://images.unsplash.com/photo-1568901346375-23c9450c58cd"
        )
    return products


def home(request):
    products = add_product_images(
        Product.objects.filter(available=True)
    )
    return render(request, 'shop/home.html', {
        'products': products
    })


def menu_page(request):
    products = add_product_images(
        Product.objects.filter(available=True)
    )
    return render(request, 'shop/menu.html', {
        'products': products
    })


def order_page(request):
    return render(request, 'shop/order.html')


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


class ProductListAPI(generics.ListAPIView):
    queryset = Product.objects.filter(available=True)
    serializer_class = ProductSerializer


class ProductDetailAPI(generics.RetrieveAPIView):
    queryset = Product.objects.filter(available=True)
    serializer_class = ProductSerializer


class OrderCreateAPI(generics.CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

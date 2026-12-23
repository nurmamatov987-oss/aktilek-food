from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/', views.menu_page, name='menu'),
    path('order/', views.order_page, name='order'),
    path('create-order/', views.create_order, name='create_order'),

    # API
    path('api/products/', views.ProductListAPI.as_view(), name='api-products'),
    path('api/products/<int:pk>/', views.ProductDetailAPI.as_view(), name='api-product-detail'),
    path('api/orders/', views.OrderCreateAPI.as_view(), name='api-orders'),
]
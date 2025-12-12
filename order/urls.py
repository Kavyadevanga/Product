from django.urls import path
from . import views

urlpatterns = [
    path('product/', views.product, name="product"),
    path('get-products/', views.get_products_by_category, name="get_products_by_category"),
    path('success/', views.order_success, name="order_success")
    
]

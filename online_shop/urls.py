from django.urls import path
from online_shop.views import products_view

urlpatterns = [
    path('', products_view, name='products_list'),
    path('products/', products_view, name='products_list'),
]
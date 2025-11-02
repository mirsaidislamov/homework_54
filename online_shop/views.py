from django.shortcuts import render
from online_shop.models import Product


def products_view(request):
    products = Product.objects.all()
    context = {'products': products}
    return render(request, 'products_list.html', context)

def product_view(request):
    pass

def category_add_view(request):
    pass

def product_add_view(request):
    pass

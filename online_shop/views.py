from django.shortcuts import render, get_object_or_404
from online_shop.models import Product


def products_view(request):
    products = Product.objects.all()
    context = {'products': products}
    return render(request, 'products_list.html', context)

def product_view(request, *args, pk, **kwargs):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})

def category_add_view(request):
    pass

def product_add_view(request):
    pass

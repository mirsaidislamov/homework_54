from django.shortcuts import render, get_object_or_404, redirect
from online_shop.models import Product, Category


def products_view(request):
    products = Product.objects.all()
    context = {'products': products}
    return render(request, 'products_list.html', context)

def product_view(request, *args, pk, **kwargs):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})

def category_add_view(request):
    if request.method == 'GET':
        return render(request, 'category_add.html')
    elif request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        Category.objects.create(name=name, description=description)
        return  redirect('products_list')

def product_add_view(request):
    pass

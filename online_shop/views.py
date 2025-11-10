from itertools import product

from django.shortcuts import render, get_object_or_404, redirect

from online_shop.forms import CategoryForm, ProductForm
from online_shop.models import Product, Category


def products_view(request):
    products = Product.objects.filter(stock__gte=1).order_by('category__name', 'name')
    context = {'products': products}
    return render(request, 'products_list.html', context)

def product_view(request, *args, pk, **kwargs):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})

def category_add_view(request):
    if request.method == 'GET':
        form = CategoryForm()
        return render(request, 'category_add.html', {'form': form})
    elif request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        Category.objects.create(name=name, description=description)
        return  redirect('products_list')

def product_add_view(request):
    if request.method == 'GET':
        form = ProductForm()
        return render(request, 'product_add.html', {'form': form})
    elif request.method == 'POST':
        form = ProductForm(data=request.POST)
        if form.is_valid():
            new_product = form.save()
            return redirect('product_detail', pk=new_product.id)
        else:
            return render(request, 'product_add.html', {'form': form})

def product_edit_view(request, *args, pk, **kwargs):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'GET':
        form = ProductForm(instance=product)
        return render(request, 'product_edit.html', {'form': form})
    elif request.method == 'POST':
        form = ProductForm(data=request.POST, instance=product)
        if form.is_valid():
            product = form.save()
            return redirect('product_detail', pk=product.id)

def product_delete_view(request, *args, pk, **kwargs):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'GET':
        return render(request, 'product_delete.html', {'product': product})
    elif request.method == 'POST':
        product.delete()
        return redirect('products_list')


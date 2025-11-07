from django.shortcuts import render, get_object_or_404, redirect
from online_shop.models import Product, Category


def products_view(request):
    products = Product.objects.filter(stock__gte=1)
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
    if request.method == 'GET':
        category = Category.objects.all()
        return render(request, 'product_add.html', {'category': category})
    elif request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        category_id = request.POST.get('category_id')
        price = request.POST.get('price')
        image = request.POST.get('image')
        stock = request.POST.get('stock')
        product = Product.objects.create(name=name, description=description, price=price, image=image, category_id=category_id, stock=stock)
        return redirect('product_detail', pk=product.id)

from django.contrib import admin
from online_shop.models import Category, Product
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id',
                    'name',
                    'description')
    list_filter = ('name',)
    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id',
                    'name',
                    'description',
                    'category',
                    'created_at',
                    'price',
                    'image',
                    'stock'
                    )
    list_filter = ('name',)
    search_fields = ('name',)

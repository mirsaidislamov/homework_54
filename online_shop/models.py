from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100,
                            unique=True,
                            verbose_name='Название категории')
    description = models.TextField(null=True,
                                   blank=True,
                                   verbose_name='Описание категории')

    def __str__(self):
        return f'{self.id} - {self.name}'


class Product(models.Model):
    name = models.CharField(max_length=100,
                            verbose_name='Наименование товара')
    description = models.TextField(null=True,
                                   blank=True,
                                   verbose_name='Описание товара')
    category = models.ForeignKey('online_shop.Category',
                                 on_delete=models.RESTRICT,
                                 verbose_name='Категория товара')
    created_at = models.DateTimeField(auto_now_add=True,
                                      verbose_name='Дата создания')
    price = models.DecimalField(max_digits=7,
                                decimal_places=2,
                                verbose_name='Цена товара')
    image = models.URLField(verbose_name='Ссылка на изображение')
    stock = models.PositiveIntegerField(default=0,
                                        verbose_name='Остаток товара')

    def __str__(self):
        return f'{self.id} - {self.name}'



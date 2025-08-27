from djmoney.models.fields import MoneyField
from django.db import models

class Category(models.Model):
    title = models.CharField(
        verbose_name='Название',
    )
    position = models.PositiveBigIntegerField(
        verbose_name='Позиция'
    )
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = 'категорию'
        verbose_name_plural = 'Категории'

class Product(models.Model):
    title = models.CharField(
        verbose_name='Название'
    )
    description = models.TextField(
        verbose_name='Описание',
        null=True,
        blank=True
    )
    photo = models.ImageField(
        verbose_name='Фото',
        null=True,
        blank=True,
        upload_to='products/'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        verbose_name='Категории',
        null=True
    )
    price = MoneyField(
        verbose_name='Цена',
        max_digits=12,  #max длина
        decimal_places=0, # знаки после запятой
        null=True, 
        default_currency=None
    )
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = 'продукт'
        verbose_name_plural = 'Продукты'
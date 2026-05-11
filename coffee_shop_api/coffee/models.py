from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField('название', max_length=100, unique=True)
    slug = models.SlugField('идентификатор', max_length=100, unique=True)
    description = models.TextField('описание', blank=True)
    created_at = models.DateTimeField('дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('дата обновления', auto_now=True)

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'категории'
        ordering = ['name']

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, verbose_name='категория', related_name='products')
    name = models.CharField('название', max_length=200)
    slug = models.SlugField('идентификатор', max_length=200, unique=True)
    description = models.TextField('описание', blank=True)
    price = models.DecimalField('цена', max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField('остаток на складе', default=0)
    is_available = models.BooleanField('доступен', default=True)
    image = models.ImageField('изображение', upload_to='products/', blank=True, null=True)
    created_at = models.DateTimeField('дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('дата обновления', auto_now=True)

    class Meta:
        verbose_name = 'товар'
        verbose_name_plural = 'товары'
        ordering = ['name']

    def __str__(self):
        return self.name

class Order(models.Model):
    STATUS_CHOICES = (
        ('pending', 'В обработке'),
        ('paid', 'Оплачен'),
        ('shipped', 'Отправлен'),
        ('delivered', 'Доставлен'),
        ('cancelled', 'Отменён'),
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='пользователь', related_name='orders')
    created_at = models.DateTimeField('дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('дата обновления', auto_now=True)
    status = models.CharField('статус', max_length=20, choices=STATUS_CHOICES, default='pending')
    total_amount = models.DecimalField('общая сумма', max_digits=10, decimal_places=2, default=0)

    class Meta:
        verbose_name = 'заказ'
        verbose_name_plural = 'заказы'
        ordering = ['-created_at']

    def __str__(self):
        return f'Заказ #{self.id} от {self.user.username}'

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name='заказ', related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, verbose_name='товар', related_name='order_items')
    quantity = models.PositiveIntegerField('количество', default=1)
    unit_price = models.DecimalField('цена за единицу', max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = 'позиция заказа'
        verbose_name_plural = 'позиции заказа'

    def __str__(self):
        return f'{self.quantity} x {self.product.name} в заказе #{self.order.id}'
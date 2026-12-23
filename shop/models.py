
from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="Тамактын аты")
    description = models.TextField(verbose_name="Сүрөттөмө")
    price = models.PositiveIntegerField(verbose_name="Баасы (сом)")
    image = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True,
        verbose_name="Сүрөт"
    )
    available = models.BooleanField(default=True, verbose_name="Сатууда")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Тамак"
        verbose_name_plural = "Тамактар"


class Order(models.Model):
    full_name = models.CharField(max_length=200, verbose_name="Аты-жөнү")
    address = models.TextField(verbose_name="Дареги")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    payment_method = models.CharField(
        max_length=20,
        choices=[
            ('MBANK', 'MBANK'),
            ('OBANK', 'O!Bank'),
        ],
        verbose_name="Төлөм ыкмасы"
    )
    total_price = models.PositiveIntegerField(verbose_name="Жалпы сумма")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказдар"
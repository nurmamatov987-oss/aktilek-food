import os
import requests
import django
from pathlib import Path
from django.core.files.base import ContentFile

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from shop.models import Product

photos = {
    "Чизбургер": "photo-1568901346375-23c9450c58cd",
    "Гамбургер": "photo-1550547660-d9450f859349",
    "Двойной бургер": "photo-1571091718767-18b5b1457add",
    "Пицца": "photo-1513104890138-7c749659a591",
    "Пепперони": "photo-1628840042765-356cda07504e",
    "Хот-дог": "photo-1612392062631-94dd858cba88",
    "Фри картошка": "photo-1573080496219-bb080dd4f877",
    "Наггетс": "photo-1562967916-eb82221dfb92",
    "Тоок канаттары": "photo-1527477396000-e27163b481c2",
    "Шаурма": "photo-1529006557810-274b9b2fc783",
    "Донер": "photo-1599487488170-d11ec9c172f0",
    "Сэндвич": "photo-1528735602780-2552fd46c7af",
    "Клаб-сэндвич": "photo-1553909489-cd47e0ef937f",
    "Хот-дог сыр менен": "photo-1612392062631-94dd858cba88",
    "Пицца Маргарита": "photo-1579751626657-72bc17010498",
    "Кола": "photo-1629203851122-3726ecdf080e",
    "Фанта": "photo-1581636625402-29b2a704ef13",
    "Спрайт": "photo-1625772299848-391b6a87d7b3",
    "Сок": "photo-1600271886742-f049cd451bba",
    "Кофе": "photo-1509042239860-f550ce710b93",
}

folder = Path("media/products")
folder.mkdir(parents=True, exist_ok=True)

for name, photo_id in photos.items():
    product = Product.objects.filter(name=name).first()

    if not product:
        print("Товар табылган жок:", name)
        continue

    url = f"https://images.unsplash.com/{photo_id}?auto=format&fit=crop&w=800&q=85"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        filename = photo_id + ".jpg"
        product.image.save(filename, ContentFile(response.content), save=True)

        print("Сүрөт кошулду:", name)

    except Exception as error:
        print("Ката:", name, error)

print("Даяр!")


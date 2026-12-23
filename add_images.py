
from pathlib import Path
import shutil
from django.conf import settings
from shop.models import Product

source = Path(settings.BASE_DIR) / "shop" / "static" / "images" / "products"
destination = Path(settings.MEDIA_ROOT) / "products"

destination.mkdir(parents=True, exist_ok=True)

photos = {
    "Чизбургер": "cheeseburger.jpg",
    "Гамбургер": "hamburger.jpg",
    "Двойной бургер": "double_burger.jpg",
    "Пицца": "pizza.jpg",
    "Пепперони": "pepperoni.jpg",
    "Хот-дог": "hotdog.jpg",
    "Фри картошка": "fries.jpg",
    "Наггетс": "nuggets.jpg",
    "Тоок канаттары": "chicken_wings.jpg",
    "Шаурма": "shawarma.jpg",
    "Донер": "doner.jpg",
    "Сэндвич": "sandwich.jpg",
    "Клаб-сэндвич": "club_sandwich.jpg",
    "Хот-дог сыр менен": "cheese_hotdog.jpg",
    "Пицца Маргарита": "margherita.jpg",
    "Кола": "cola.jpg",
    "Фанта": "fanta.jpg",
    "Спрайт": "sprite.jpg",
    "Сок": "juice.jpg",
    "Кофе": "coffee.jpg",
}

for name, filename in photos.items():
    src = source / filename

    if not src.exists():
        print("Сүрөт табылган жок:", filename)
        continue

    product = Product.objects.filter(name=name).first()

    if product:
        shutil.copy2(src, destination / filename)
        product.image = f"products/{filename}"
        product.save()
        print("Кошулду:", name)

print("БҮТТҮ! Сүрөттөр байланыштырылды!")

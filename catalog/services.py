from django.db import transaction

from .models import Category, Offer, Product, Shop


@transaction.atomic
def save_product(url, data, shop_name, category_name=None):
    product_data = data.copy()
    offer_data = {
        "price": product_data.pop("price"),
        "is_available": product_data.pop("is_available"),
    }

    offer = Offer.objects.filter(url=url).first()
    if offer:
        product = offer.product
        for field, value in product_data.items():
            setattr(product, field, value)
        product.save()
    else:
        product = Product.objects.create(**product_data)

    Offer.objects.update_or_create(
        url=url,
        defaults={
            **offer_data,
            "product": product,
            "shop": Shop.objects.get(name=shop_name),
        },
    )

    if category_name:
        category, _ = Category.objects.get_or_create(name=category_name)
        product.categories.add(category)

    return product
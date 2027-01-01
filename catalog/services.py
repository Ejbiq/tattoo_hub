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
        if product.offers.count() == 1:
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
            "image_url": product_data.pop("image_url", ""),
        },
    )

    if category_name:
        category, _ = Category.objects.get_or_create(name=category_name)
        product.categories.add(category)

    return product


@transaction.atomic
def merge_products(products):
    target, *duplicates = products
    for duplicate in duplicates:
        duplicate.offers.update(product=target)
        target.categories.add(*duplicate.categories.all())
        target.specifications = {**duplicate.specifications, **target.specifications}
        target.brand = target.brand or duplicate.brand
        duplicate.delete()
    target.save()

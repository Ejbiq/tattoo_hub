from django.db.models import Prefetch, Q

from catalog.models import Offer, Product

from .client import ask_model

SCHEMA = {
    "type": "object",
    "properties": {
        "recommendations": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "product_id": {"type": "integer"},
                    "reason": {"type": "string"},
                },
                "required": ["product_id", "reason"],
            },
        }
    },
    "required": ["recommendations"],
}


def get_candidates(query, budget, limit=12):
    offers = Offer.objects.filter(is_available=True, price__lte=budget)
    queryset = Product.objects.filter(
        offers__is_available=True, offers__price__lte=budget
    )
    for word in query.split():
        queryset = queryset.filter(
            Q(name__icontains=word) | Q(categories__name__icontains=word)
        )

    # The advisor must not recommend anaesthetic products
    queryset = queryset.exclude(name__icontains="numb").exclude(
        name__icontains="znieczul"
    )

    return list(
        queryset.distinct().prefetch_related(Prefetch("offers", queryset=offers))[
            :limit
        ]
    )


def recommend(query, budget, role):
    products = {product.id: product for product in get_candidates(query, budget)}
    if not products:
        return []

    lines = [
        f"{p.id} | {p.name} | {p.offers.all()[0].price} PLN | {p.specifications}"
        for p in products.values()
    ]
    prompt = (
        "You help choose tattoo equipment. Answer in Polish. "
        "Pick up to 3 products only from the list and give a short reason "
        "based on the listed data. Do not invent features.\n"
        "Mention only facts from the product name and specifications. "
        "No marketing words and no claims about safety or quality. "
        "One short sentence per product.\n"
        f"User level: {role}. Looking for: {query}.\n" + "\n".join(lines)
    )

    results = {}
    for item in ask_model(prompt, SCHEMA)["recommendations"]:
        product = products.get(item["product_id"])  # Ignore made-up IDs
        if product:
            results[product.id] = {
                "product_id": product.id,
                "name": product.name,
                "price": str(product.offers.all()[0].price),
                "reason": item["reason"],
            }
    return list(results.values())[:3]

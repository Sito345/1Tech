# from decimal import Decimal
# from django.utils.text import slugify
# from django.core.exceptions import ValidationError
# from django.db.models import Sum


# def generate_unique_slug(instance, value, slug_field="slug"):
#     """
#     Takrorlanmaydigan slug yaratish.
#     """
#     slug = slugify(value)
#     unique_slug = slug
#     counter = 1

#     ModelClass = instance.__class__

#     while ModelClass.objects.filter(
#         **{slug_field: unique_slug}
#     ).exclude(pk=instance.pk).exists():
#         unique_slug = f"{slug}-{counter}"
#         counter += 1

#     return unique_slug


# def calculate_discount(price, discount):
#     """
#     Chegirmani hisoblash.
#     """
#     if discount <= 0:
#         return price

#     if discount > 100:
#         raise ValidationError("Chegirma 100 dan katta bo'lmasligi kerak")

#     return price - (price * Decimal(discount) / Decimal("100"))


# def calculate_cart_total(cart_items):
#     """
#     Savatchadagi umumiy narxni hisoblash.
#     """
#     total = Decimal("0.00")

#     for item in cart_items:
#         total += item.product.price * item.quantity

#     return total


# def check_stock(product, quantity):
#     """
#     Mahsulot omborda yetarliligini tekshirish.
#     """
#     if product.stock < quantity:
#         raise ValidationError(
#             f"Mahsulotdan yetarli miqdorda mavjud emas. "
#             f"Mavjud: {product.stock}"
#         )

#     return True


# def update_product_stock(product, quantity):
#     """
#     Mahsulot qoldig'ini kamaytirish.
#     """
#     check_stock(product, quantity)

#     product.stock -= quantity
#     product.save(update_fields=["stock"])

#     return product.stock


# def get_order_total(order_items):
#     """
#     Buyurtmaning umumiy narxini hisoblash.
#     """
#     return sum(
#         (item.price * item.quantity for item in order_items),
#         Decimal("0.00")
#     )


# def format_price(price):
#     """
#     Narxni chiroyli formatlash.
#     """
#     return f"{price:,.0f} so'm".replace(",", " ")


# def get_product_discount_price(product):
#     """
#     Mahsulot chegirmali narxini qaytarish.
#     """
#     if product.discount:
#         return calculate_discount(
#             product.price,
#             product.discount
#         )

#     return product.price




from datetime import timedelta
from django.forms.models import BaseInlineFormSet
from django.contrib import admin
from django.db.models import F, Sum
from django.utils import timezone
from django.utils.html import format_html

from .models import (
    Brand,
    Category,
    Comment,
    Contact,
    Order,
    OrderItem,
    Post,
    Product,
    ProductImage,
    Subscribe,
)


def fmt_sum(val):
    return f"{int(val or 0):,}".replace(",", " ") + " so'm"

class ProductImageFormSet(BaseInlineFormSet):
    def __init__(self, *args, **kwargs):
        instance = kwargs.get("instance")
        existing = set()
        if instance and instance.pk:
            existing = set(instance.images.values_list("title", flat=True))
        missing = [t for t in ("Kamera bloki", "Yon qirra", "To'plam") if t not in existing]
        if missing and "initial" not in kwargs:
            kwargs["initial"] = [{"title": t} for t in missing]
        super().__init__(*args, **kwargs)


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    formset = ProductImageFormSet
    extra = 3
    max_num = 3
    fields = ("preview", "title", "image")
    readonly_fields = ("preview",)

    def get_extra(self, request, obj=None, **kwargs):
        if obj and obj.pk:
            return max(0, 3 - obj.images.count())
        return 3

    @admin.display(description="Ko'rinishi")
    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:54px;height:54px;object-fit:contain;border-radius:8px;background:#f1f5f9;">',
                obj.image.url,
            )
        return "Rasm tanlanmagan"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "icon", "name", "slug", "is_menu", "products_count")
    list_editable = ("is_menu",)
    search_fields = ("name",)
    readonly_fields = ("slug",)

    @admin.display(description="Mahsulotlar")
    def products_count(self, obj):
        return obj.products.count()


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("id", "logo_preview", "name", "slug", "is_popular", "products_count")
    list_editable = ("is_popular",)
    search_fields = ("name",)
    readonly_fields = ("slug",)

    @admin.display(description="Logo")
    def logo_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:28px;border-radius:6px;">', obj.image.url)
        return "—"

    @admin.display(description="Mahsulotlar")
    def products_count(self, obj):
        return obj.products.count()


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "thumb_preview",
        "title",
        "category",
        "brand",
        "price",
        "old_price",
        "is_flash",
        "is_popular",
        "is_new",
        "view_count",
    )
    list_filter = ("category", "brand", "is_flash", "is_popular", "is_new", "created_at")
    list_editable = ("price", "old_price", "is_flash", "is_popular", "is_new")
    search_fields = ("title", "short_description", "tags")
    readonly_fields = ("slug", "view_count", "created_at", "main_image_preview")
    inlines = [ProductImageInline]
    actions = ["make_flash", "remove_flash", "make_popular"]

    @admin.display(description="Asosiy rasm ko'rinishi")
    def main_image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height:140px;object-fit:contain;border-radius:12px;background:#f1f5f9;padding:6px;">',
                obj.image.url,
            )
        return "Rasm yuklanmagan"

    @admin.display(description="Rasm")
    def thumb_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:40px;height:40px;object-fit:contain;border-radius:8px;background:#f1f5f9;">',
                obj.image.url,
            )
        return "—"

    @admin.action(description="Kun taklifiga (Flash) qo'shish")
    def make_flash(self, request, queryset):
        queryset.update(is_flash=True)

    @admin.action(description="Kun taklifidan (Flash) olish")
    def remove_flash(self, request, queryset):
        queryset.update(is_flash=False)

    @admin.action(description="Mashhur mahsulot qilish")
    def make_popular(self, request, queryset):
        queryset.update(is_popular=True)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "view_count", "created_at")
    search_fields = ("title", "short_description", "tags")
    readonly_fields = ("slug", "view_count", "created_at")


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("id", "product", "user", "short_msg", "is_sub", "created_at")
    list_filter = ("is_sub", "created_at")
    search_fields = ("message", "product__title", "user__username")

    @admin.display(description="Izoh")
    def short_msg(self, obj):
        return obj.message[:60]


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product", "title", "price", "qty")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "phone", "total_price_fmt", "delivery", "payment", "is_done", "created_at")
    list_filter = ("is_done", "delivery", "payment", "created_at")
    list_editable = ("is_done",)
    search_fields = ("full_name", "phone", "address")
    readonly_fields = ("created_at",)
    inlines = [OrderItemInline]
    actions = ["mark_done", "mark_pending"]

    @admin.display(description="Summa", ordering="total_price")
    def total_price_fmt(self, obj):
        return fmt_sum(obj.total_price)

    @admin.action(description="Tanlangan buyurtmalarni bajarildi deb belgilash")
    def mark_done(self, request, queryset):
        queryset.update(is_done=True)

    @admin.action(description="Kutilmoqda holatiga qaytarish")
    def mark_pending(self, request, queryset):
        queryset.update(is_done=False)


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("id", "phone", "short_msg", "is_contacted", "is_trash")
    list_filter = ("is_contacted", "is_trash")
    list_editable = ("is_contacted", "is_trash")
    search_fields = ("phone", "message")
    readonly_fields = ("slug",)
    actions = ["mark_contacted", "move_to_trash"]

    @admin.display(description="Xabar")
    def short_msg(self, obj):
        return obj.message[:60]

    @admin.action(description="Bog'lanildi deb belgilash")
    def mark_contacted(self, request, queryset):
        queryset.update(is_contacted=True)

    @admin.action(description="Korzinkaga o'tkazish")
    def move_to_trash(self, request, queryset):
        queryset.update(is_trash=True)


@admin.register(Subscribe)
class SubscribeAdmin(admin.ModelAdmin):
    list_display = ("id", "email", "is_active")
    list_filter = ("is_active",)
    list_editable = ("is_active",)
    search_fields = ("email",)


def shop_admin_index(request, extra_context=None):
    done_income = Order.objects.filter(is_done=True).aggregate(s=Sum("total_price"))["s"] or 0
    pending_income = Order.objects.filter(is_done=False).aggregate(s=Sum("total_price"))["s"] or 0
    total_income = done_income + pending_income
    sold_qty = OrderItem.objects.aggregate(s=Sum("qty"))["s"] or 0

    today = timezone.localdate()
    day_names = ["Du", "Se", "Cho", "Pa", "Ju", "Sha", "Ya"]
    raw_days = []
    for offset in range(6, -1, -1):
        d = today - timedelta(days=offset)
        day_sum = Order.objects.filter(created_at__date=d).aggregate(s=Sum("total_price"))["s"] or 0
        raw_days.append({"label": day_names[d.weekday()], "amount": day_sum})

    max_day = max((x["amount"] for x in raw_days), default=0) or 1
    weekly_sales = [
        {
            "label": x["label"],
            "amount_fmt": fmt_sum(x["amount"]),
            "pct": max(8, int((x["amount"] * 100) / max_day)) if x["amount"] else 8,
        }
        for x in raw_days
    ]

    top_sold = [
        {
            "title": row["title"],
            "qty": row["total_qty"] or 0,
            "sum_fmt": fmt_sum(row["total_sum"]),
        }
        for row in (
            OrderItem.objects.values("title")
            .annotate(total_qty=Sum("qty"), total_sum=Sum(F("price") * F("qty")))
            .order_by("-total_qty")[:5]
        )
    ]

    stats = {
        "done_income": fmt_sum(done_income),
        "done_income_raw": done_income,
        "pending_income": fmt_sum(pending_income),
        "total_income": fmt_sum(total_income),
        "orders_count": Order.objects.count(),
        "done_orders": Order.objects.filter(is_done=True).count(),
        "pending_orders": Order.objects.filter(is_done=False).count(),
        "products_count": Product.objects.count(),
        "flash_count": Product.objects.filter(is_flash=True).count(),
        "categories_count": Category.objects.count(),
        "brands_count": Brand.objects.count(),
        "sold_qty": sold_qty,
        "unread_contacts": Contact.objects.filter(is_contacted=False, is_trash=False).count(),
        "subscribers_count": Subscribe.objects.filter(is_active=True).count(),
        "comments_count": Comment.objects.count(),
        "posts_count": Post.objects.count(),
    }

    context = {
        **(extra_context or {}),
        "stats": stats,
        "weekly_sales": weekly_sales,
        "top_sold": top_sold,
        "top_viewed": Product.objects.order_by("-view_count")[:5],
        "recent_orders": Order.objects.order_by("-id")[:6],
        "recent_contacts": Contact.objects.filter(is_trash=False).order_by("-id")[:5],
    }
    return admin.site.original_index(request, context)


if not hasattr(admin.site, "original_index"):
    admin.site.original_index = admin.site.index
    admin.site.index = shop_admin_index
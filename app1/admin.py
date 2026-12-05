from django.contrib import admin
from .models import Category, Brand, Product, ProductImage, Post, Comment, Contact, Subscribe



@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'is_menu']
    search_fields = ['name']
    list_display_links = ['name', 'slug']


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'is_popular']
    search_fields = ['name']
    list_display_links = ['name', 'slug']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'old_price', 'category', 'brand']
    search_fields = ['title']
    list_display_links = ['title']


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['product', 'image']


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'view_count', 'created_at']
    search_fields = ['title']
    list_display_links = ['title']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['user', 'product', 'message', 'created_at']


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'message', 'slug']


@admin.register(Subscribe)
class SubscribeAdmin(admin.ModelAdmin):
    list_display = ['email', 'is_active']
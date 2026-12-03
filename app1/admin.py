from django.contrib import admin
from .models import Category, Comment, Contact, NewImage, Subscribe, Post

# Register your models here.


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'is_menu'] 
    search_fields = ['name']
    list_display_links = ['name', 'slug']
    
    
    
    
@admin.register(NewImage)
class NewImageAdmin(admin.ModelAdmin):
    list_display = ['new', 'image']
    




@admin.register(Contact)
class Contactadmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'message', 'slug']

    
    
    
    
    
    
    
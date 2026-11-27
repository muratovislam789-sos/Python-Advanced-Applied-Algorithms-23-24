from django.contrib import admin
from .models import Category, Product, Review

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'category', 'price', 'description', 'image']
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ['name', 'price', 'category']
    list_editable = ['name', 'price']

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ["author_name", "product", "rating", "created_at"]
    list_filter = ["rating", "created_at"]
    search_fields = ["author_name", "text", "product__name"]
    readonly_fields = ["created_at"]

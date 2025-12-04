from django.contrib import admin
from .models import Category, Dish

# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_featured', 'is_available')
    list_filter = ('category', 'is_featured', 'is_available')
    search_fields = ('name', 'description')
    list_editable = ('price', 'is_featured', 'is_available')
    
    # Configuration to handle image upload via admin
    fieldsets = (
        (None, {
            'fields': ('name', 'description', 'price', 'category', 'image')
        }),
        ('Status', {
            'fields': ('is_available', 'is_featured'),
        }),
    )
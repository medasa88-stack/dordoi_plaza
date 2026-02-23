from django.contrib import admin
from .models import Product, Category, SubCategory, SecondCategory, SecondSubCategory


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('Name', 'link', 'secondsubcategory')
    search_fields = ('Name',)
    list_filter = ('secondsubcategory',)    


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    pass


@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):   
    pass


@admin.register(SecondCategory)
class SecondCategoryAdmin(admin.ModelAdmin):    
    pass


@admin.register(SecondSubCategory)      
class SecondSubCategoryAdmin(admin.ModelAdmin):    
    pass




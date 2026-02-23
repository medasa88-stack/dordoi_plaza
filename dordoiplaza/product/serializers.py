from rest_framework import serializers
from .models import Product, Category, SubCategory, SecondCategory, SecondSubCategory


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class SubCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = '__all__'


class SecondCategorySerializer(serializers.ModelSerializer):    
    class Meta:
        model = SecondCategory
        fields = '__all__'


class SecondSubCategorySerializer(serializers.ModelSerializer):   
    class Meta:
        model = SecondSubCategory
        fields = '__all__'



class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'



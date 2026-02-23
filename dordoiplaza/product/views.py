from django.shortcuts import render
from .models import Product, Category, SubCategory, SecondCategory, SecondSubCategory
from .serializers import ProductSerializer, CategorySerializer, SubCategorySerializer, SecondCategorySerializer, SecondSubCategorySerializer
from rest_framework import viewsets, mixins



class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer    


class SubCategoryViewSet(viewsets.ModelViewSet):
    queryset = SubCategory.objects.all()
    serializer_class = SubCategorySerializer    


class SecondCategoryViewSet(viewsets.ModelViewSet):
    queryset = SecondCategory.objects.all()
    serializer_class = SecondCategorySerializer 


class SecondSubCategoryViewSet(viewsets.ModelViewSet):
    queryset = SecondSubCategory.objects.all()
    serializer_class = SecondSubCategorySerializer        
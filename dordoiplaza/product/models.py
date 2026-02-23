from django.db import models


class Category(models.Model):
    name = models.CharField(verbose_name="Category Name", max_length=255)

    def __str__(self):
        return self.name
    
    
class SubCategory(models.Model):
    name = models.CharField(verbose_name="SubCategory Name", max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.name  
    
    
class SecondCategory(models.Model):
    name = models.CharField(verbose_name="Second Category Name", max_length=255)
    def __str__(self):
        return self.name   
    

class SecondSubCategory(models.Model):
    name = models.CharField(verbose_name="Second SubCategory Name", max_length=255)
    second_category = models.ForeignKey(SecondCategory, on_delete=models.CASCADE)

    def __str__(self):
        return self.name       
    
 
class Product(models.Model):
    Name = models.CharField(verbose_name="Product Name", max_length=255)
    logo = models.ImageField(verbose_name="Product Logo", upload_to='product_logos/', null=True, blank=True)
    link = models.URLField()
    secondsubcategory = models.ForeignKey(SecondSubCategory, on_delete=models.CASCADE)    

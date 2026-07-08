from django.db import models
from django.db.models import Sum
from blog.models import BlogTagModel
import random
from slugify import slugify


class CategoryModel(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.FileField(upload_to='images/category')
    seo_title = models.CharField(max_length=70, blank=True)
    seo_description = models.CharField(max_length=160, blank=True)

    def __str__(self):
        return self.title.upper()

    def no_of_product(self):
        return ProductModel.objects.filter(category=self).count()



class ProductWeightModel(models.Model):
    weight = models.CharField(max_length=100)

    def __str__(self):
        return self.weight.upper()


class ProductModel(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(blank=True, null=True)
    category = models.ForeignKey(CategoryModel, on_delete=models.CASCADE)
    description = models.TextField()
    image = models.FileField(upload_to='images/product')
    keys = models.TextField(null=True, blank=True)
    weight = models.ForeignKey(ProductWeightModel, on_delete=models.SET_NULL, null=True, blank=True)
    seo_title = models.CharField(max_length=70, blank=True)
    seo_description = models.CharField(max_length=160, blank=True)

    def save(self, *args, **kwargs):
        keys = "{} {} {}".format(self.name, self.category.title, self.description)
        self.keys = keys
        self.slug = slugify(self.name.lower())
        super(ProductModel, self).save(*args, **kwargs)
    
    def has_variant(self):
        return ProductVariantModel.objects.filter(product=self).count()
        
    def has_many_variant(self):
        variants = ProductVariantModel.objects.filter(product=self).count()
        if variants > 1:
            return True
        return False
        
    def start_price(self):
        return ProductVariantModel.objects.filter(product=self).order_by('price').first().price
        
    def end_price(self):
        return ProductVariantModel.objects.filter(product=self).order_by('price').last().price
        
    def first_variant(self):
        return ProductVariantModel.objects.filter(product=self).order_by('price').first()
        
    def all_variants(self):
        return ProductVariantModel.objects.filter(product=self)

    def __str__(self):
        return self.name.upper()


class ProductSizeModel(models.Model):
    size = models.CharField(max_length=100)

    def __str__(self):
        return self.size.upper()



class ProductVariantModel(models.Model):
    product = models.ForeignKey(ProductModel, on_delete=models.CASCADE, related_name='variant')
    slug = models.SlugField(blank=True, null=True)
    size = models.ForeignKey(ProductSizeModel, on_delete=models.CASCADE, null=True, blank=True)
    price = models.FloatField()
    main_view = models.FileField(upload_to='images/product_variant', blank=True, null=True)
    side_view = models.FileField(upload_to='images/product_variant', blank=True, null=True)
    top_view = models.FileField(upload_to='images/product_variant', blank=True, null=True)
    keys = models.CharField(max_length=200, null=True, blank=True)

    def save(self, *args, **kwargs):
        keys = "{} {} {} {}".format(self.product.name, self.product.category.title, self.size, self.product.description)
        self.keys = keys
        self.slug = slugify(self.product.name.lower() + ' - ' + self.size.size.lower())
        super(ProductVariantModel, self).save(*args, **kwargs)

    def related_products(self):
        return sorted(ProductModel.objects.filter(category=self.product.category).exclude(pk=self.product.id),
                      key=lambda x: random.random())[:4]
                      
    def other_sizes(self):
        return ProductVariantModel.objects.filter(product=self.product)


class SponsoredProductModel(models.Model):
    name = models.CharField(max_length=200)
    image = models.FileField(upload_to='images/sponsored_product')
    url = models.URLField()
    tag = models.ManyToManyField(BlogTagModel, blank=True)
    STATUS = (('in stock', 'IN STOCK'), ('out of stock', 'OUT OF STOCK'))
    status = models.CharField(max_length=20, choices=STATUS, default='in stock')


    def __str__(self):
        return self.name.upper()

from django.db import models
from django.contrib.auth.models import User
import random
from slugify import slugify


class BlogCategoryModel(models.Model):
    title = models.CharField(max_length=250)

    def __str__(self):
        return self.title.upper()

    def no_of_post(self):
        return BlogPostModel.objects.filter(category=self).count()
        
        
class BlogTagModel(models.Model):
    title = models.CharField(max_length=250)

    def __str__(self):
        return self.title.upper()
        

class AdsModel(models.Model):
    title = models.CharField(max_length=250)
    store = models.CharField(max_length=100)
    category = models.ForeignKey(BlogCategoryModel, on_delete=models.CASCADE)
    tag = models.ManyToManyField(BlogTagModel, blank=True)
    description = models.TextField()
    image = models.FileField(upload_to='images/blog/ads')
    url = models.URLField()
    no_of_views = models.IntegerField(blank=True, default=0)
    no_of_clicks = models.IntegerField(blank=True, default=0)
    STATUS = (('active', 'ACTIVE'), ('inactive', 'INACTIVE'))
    status = models.CharField(max_length=20, choices=STATUS, default='active')
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)

    def __str__(self):
        return self.title.upper()
        
        
class BlogPostModel(models.Model):
    slug = models.SlugField(blank=True, null=True)
    title = models.CharField(max_length=250)
    category = models.ForeignKey(BlogCategoryModel, on_delete=models.CASCADE)
    tag = models.ManyToManyField(BlogTagModel, blank=True)
    description = models.TextField()
    image = models.FileField(upload_to='images/blog/post')
    blog_detail = models.TextField()
    no_of_views = models.IntegerField(blank=True, default=0)
    STATUS = (('active', 'ACTIVE'), ('inactive', 'INACTIVE'))
    status = models.CharField(max_length=20, choices=STATUS, default='active')
    key = models.CharField(max_length=250, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    def __str__(self):
        return self.title.upper()
        
    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        self.key = str(self.title) + str(self.category.title)
        super(BlogPostModel, self).save(*args, **kwargs)
               
        
class BlogCommentModel(models.Model):
    post = models.ForeignKey(BlogPostModel, related_name='comment', on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    comments = models.TextField()
    STATUS = (('active', 'ACTIVE'), ('inactive', 'INACTIVE'))
    status = models.CharField(max_length=20, choices=STATUS, default='active', blank=True)


class BlogResponseModel(models.Model):
    comment = models.ForeignKey(BlogCommentModel, on_delete=models.CASCADE)
    response = models.TextField()
    STATUS = (('active', 'ACTIVE'), ('inactive', 'INACTIVE'))
    status = models.CharField(max_length=20, choices=STATUS, default='active')




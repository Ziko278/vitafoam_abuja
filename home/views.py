
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView
from django.core.exceptions import PermissionDenied
from django.conf import settings
from django.contrib.sites.shortcuts import get_current_site
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.template import RequestContext
from django.http import HttpResponse
from django.urls import reverse
import random
from django.contrib.auth.models import User
from site_setup.models import SiteHeroModel, SiteSetupModel
from catalog.models import *
from email.mime.text import MIMEText
from blog.models import *
from blog.forms import *


def test(request):
    context = {
        'domain': get_current_site(request)
    }
    return render(request, 'home/mail/admin_order.html', context)
    

class HomePageView(TemplateView):
    template_name = 'home/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['banner_list'] = SiteHeroModel.objects.filter(status='active')[:4]
        context['category_list'] = CategoryModel.objects.all()[:3]
        context['product_list'] = sorted(ProductModel.objects.all(), key=lambda x: random.random())[:15]
        context['sponsored_product_list'] = sorted(SponsoredProductModel.objects.all(), key=lambda x: random.random())[:20]

        return context
        
    
class WeightSelectView(TemplateView):
    template_name = 'home/weight_select.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['weight_list'] = ProductWeightModel.objects.all()
        return context


class ShopView(ListView):
    model = ProductVariantModel
    template_name = 'home/shop.html'
    context_object_name = 'product_list'
    paginate_by = 15

    def get_queryset(self):
        filter = self.kwargs.get('filter')
        if filter == 'all':
            return sorted(ProductModel.objects.all(), key=lambda x: random.random())
        return ProductModel.objects.filter(category__title=filter)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter'] = self.kwargs.get('filter')
        context['category_list'] = CategoryModel.objects.all()
        context['sponsored_product_list'] = sorted(SponsoredProductModel.objects.all(), key=lambda x: random.random())[:20]

        return context

class ShopByWeightView(ListView):
    model = ProductVariantModel
    template_name = 'home/shop_by_weight.html'
    context_object_name = 'product_list'
    paginate_by = 15

    def get_queryset(self):
        weight = self.kwargs.get('weight')
        return ProductModel.objects.filter(weight__weight=weight)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['weight'] = self.kwargs.get('weight')
        context['weight_list'] = ProductWeightModel.objects.all()
        context['sponsored_product_list'] = sorted(SponsoredProductModel.objects.all(), key=lambda x: random.random())[:20]

        return context


def pre_search_view(request):
    search = request.GET['search']
    return redirect(reverse('search', kwargs={'search': search}))


class ShopSearchView(ListView):
    model = ProductVariantModel
    template_name = 'home/search.html'
    context_object_name = 'product_list'
    paginate_by = 15

    def get_queryset(self):
        search = self.kwargs.get('search').strip()
        return sorted(ProductModel.objects.filter(keys__icontains=search), key=lambda x: random.random())

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search'] = self.kwargs.get('search')
        context['category_list'] = CategoryModel.objects.all()
        context['sponsored_product_list'] = sorted(SponsoredProductModel.objects.all(), key=lambda x: random.random())[:20]

        return context


class ShopDetailView(DetailView):
    model = ProductVariantModel
    template_name = 'home/product_detail.html'
    context_object_name = 'variant'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['sponsored_product_list'] = sorted(SponsoredProductModel.objects.all(), key=lambda x: random.random())[:20]

        return context


class AboutPageView(TemplateView):
    template_name = 'home/about.html'


class ReturnPolicyView(TemplateView):
    template_name = 'home/return_policy.html'


class ContactView(TemplateView):
    template_name = 'home/contact.html'


class BlogHomeView(ListView):
    model = BlogPostModel
    template_name = 'home/blog/index.html'
    context_object_name = 'blog_post_list'
    paginate_by = 8

    def get_queryset(self):
        return BlogPostModel.objects.order_by('created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['recent_post_list'] = BlogPostModel.objects.all().order_by('created_at').reverse()[:8]
        context['tag_list'] = BlogTagModel.objects.all().order_by('title')
        context['category_list'] = BlogCategoryModel.objects.all().order_by('title')
        context['sponsored_product_list'] = sorted(SponsoredProductModel.objects.all(), key=lambda x: random.random())[:20]

        return context


class BlogDetailView(DetailView):
    model = BlogPostModel
    template_name = 'home/blog/detail.html'
    context_object_name = 'post'

    def get_object(self):
        slug = self.kwargs.get('slug').strip()
        return get_object_or_404(BlogPostModel, slug=slug)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['recent_post_list'] = BlogPostModel.objects.all().order_by('created_at').reverse()[:8]
        context['tag_list'] = BlogTagModel.objects.all().order_by('title')
        context['category_list'] = BlogCategoryModel.objects.all().order_by('title')
        context['comment_form'] = BlogCommentForm()
        slug = self.kwargs.get('slug')
        post = get_object_or_404(BlogPostModel, slug=slug)
        ads = sorted(AdsModel.objects.filter(category=post.category), key=lambda x: random.random())
        if ads:
            ads = ads[0]
            ads.no_of_views += 1
            ads.save()
        context['ads'] = ads
        context['sponsored_product_list'] = sorted(SponsoredProductModel.objects.all(), key=lambda x: random.random())[:20]

        return context


def blog_pre_search_view(request):
    search = request.GET['search'].strip()
    return redirect(reverse('blog_search', kwargs={'search': search}))


class BlogSearchView(ListView):
    model = BlogPostModel
    template_name = 'home/blog/filter.html'
    context_object_name = 'blog_post_list'
    paginate_by = 8

    def get_queryset(self):
        search = self.kwargs.get('search').strip()
        return BlogPostModel.objects.filter(key__icontains=search).order_by('created_at').reverse()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter'] = self.kwargs.get('search')
        context['recent_post_list'] = BlogPostModel.objects.all().order_by('created_at').reverse()[:8]
        context['tag_list'] = BlogTagModel.objects.all().order_by('title')
        context['category_list'] = BlogCategoryModel.objects.all().order_by('title')
        context['sponsored_product_list'] = sorted(SponsoredProductModel.objects.all(), key=lambda x: random.random())[:20]

        return context



class CategoryBlogView(ListView):
    model = BlogPostModel
    template_name = 'home/blog/filter.html'
    context_object_name = 'blog_post_list'
    paginate_by = 8

    def get_queryset(self):
        category = self.kwargs.get('category').strip()
        return BlogPostModel.objects.filter(category__title=category).order_by('created_at').reverse()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter'] = self.kwargs.get('category')
        context['recent_post_list'] = BlogPostModel.objects.all().order_by('created_at').reverse()
        context['tag_list'] = BlogTagModel.objects.all().order_by('title')
        context['category_list'] = BlogCategoryModel.objects.all().order_by('title')

        return context

class TagBlogView(ListView):
    model = BlogPostModel
    template_name = 'home/blog/filter.html'
    context_object_name = 'blog_post_list'
    paginate_by = 8

    def get_queryset(self):
        tag_name = self.kwargs.get('tag').strip()
        tag = get_object_or_404(BlogTagModel, title=tag_name)
        return BlogPostModel.objects.filter(tag__in=[tag]).order_by('created_at').reverse()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter'] = self.kwargs.get('tag')
        context['recent_post_list'] = BlogPostModel.objects.all().order_by('created_at').reverse()
        context['tag_list'] = BlogTagModel.objects.all().order_by('title')
        context['category_list'] = BlogCategoryModel.objects.all().order_by('title')

        return context


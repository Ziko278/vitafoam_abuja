from django.shortcuts import render, redirect
from django.views.generic import TemplateView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic.list import ListView
from django.contrib.messages.views import SuccessMessageMixin, messages
from django.views.generic.detail import DetailView
from django.template import RequestContext
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse
from django.urls import reverse
from django.contrib.auth.models import User
from django.db.models import Q, Sum
from datetime import date, datetime, timedelta
from django.shortcuts import get_object_or_404
from blog.models import *
from blog.forms import *


class BlogCategoryCreateView(SuccessMessageMixin, CreateView):
    model = BlogCategoryModel
    form_class = BlogCategoryForm
    template_name = 'blog/category/create.html'
    success_message = 'Blog Category Added Successfully'

    def get_success_url(self):
        return reverse('blog_category_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class BlogCategoryListView(ListView):
    model = BlogCategoryModel
    fields = '__all__'
    template_name = 'blog/category/index.html'
    context_object_name = "category_list"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = BlogCategoryForm()
        return context


class BlogCategoryDetailView(LoginRequiredMixin, DetailView):
    model = BlogCategoryModel
    fields = '__all__'
    template_name = 'blog/category/detail.html'
    context_object_name = "category"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context
        
        
class BlogCategoryUpdateView(SuccessMessageMixin, UpdateView):
    model = BlogCategoryModel
    form_class = BlogCategoryForm
    template_name = template_name = 'blog/category/edit.html'
    success_message = 'Blog Category Successfully Updated'

    def get_success_url(self):
        return reverse('blog_category_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class BlogCategoryDeleteView(DeleteView):
    model = BlogCategoryModel
    template_name = 'blog/category/delete.html'
    context_object_name = "category"

    def get_success_url(self):
        return reverse('blog_category_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context
        
        
class BlogTagCreateView(SuccessMessageMixin, CreateView):
    model = BlogTagModel
    form_class = BlogTagForm
    template_name = 'blog/tag/create.html'
    success_message = 'Blog Tag Added Successfully'

    def get_success_url(self):
        return reverse('blog_tag_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class BlogTagListView(ListView):
    model = BlogTagModel
    fields = '__all__'
    template_name = 'blog/tag/index.html'
    context_object_name = "tag_list"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = BlogTagForm()
        return context


class BlogTagDetailView(LoginRequiredMixin, DetailView):
    model = BlogTagModel
    fields = '__all__'
    template_name = 'blog/tag/detail.html'
    context_object_name = "tag"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context
        
        
class BlogTagUpdateView(SuccessMessageMixin, UpdateView):
    model = BlogTagModel
    form_class = BlogTagForm
    template_name = template_name = 'blog/tag/edit.html'
    success_message = 'Blog Tag Successfully Updated'

    def get_success_url(self):
        return reverse('blog_tag_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class BlogTagDeleteView(DeleteView):
    model = BlogTagModel
    template_name = 'blog/tag/delete.html'
    context_object_name = "tag"

    def get_success_url(self):
        return reverse('blog_tag_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context
        
        
class AdsCreateView(SuccessMessageMixin, CreateView):
    model = AdsModel
    form_class = AdsForm
    template_name = 'blog/ads/index.html'
    success_message = 'Advert Added Successfully'

    def get_success_url(self):
        return reverse('blog_ads_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class AdsListView(ListView):
    model = AdsModel
    fields = '__all__'
    template_name = 'blog/ads/index.html'
    context_object_name = "ads_list"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = AdsForm()
        return context


class AdsDetailView(LoginRequiredMixin, DetailView):
    model = AdsModel
    fields = '__all__'
    template_name = 'blog/ads/detail.html'
    context_object_name = "ads"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context
        
        
class AdsUpdateView(SuccessMessageMixin, UpdateView):
    model = AdsModel
    form_class = AdsForm
    template_name = template_name = 'blog/ads/edit.html'
    success_message = 'Advert Successfully Updated'

    def get_success_url(self):
        return reverse('blog_ads_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class AdsDeleteView(DeleteView):
    model = AdsModel
    template_name = 'blog/ads/delete.html'
    context_object_name = "ads"

    def get_success_url(self):
        return reverse('blog_ads_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context
        
        
class BlogPostCreateView(SuccessMessageMixin, CreateView):
    model = BlogPostModel
    form_class = BlogPostForm
    template_name = 'blog/post/create.html'
    success_message = 'Blog Post Added Successfully'

    def get_success_url(self):
        return reverse('blog_post_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class BlogPostListView(ListView):
    model = BlogPostModel
    fields = '__all__'
    template_name = 'blog/post/index.html'
    context_object_name = "post_list"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = BlogPostForm()
        return context


class BlogPostDetailView(LoginRequiredMixin, DetailView):
    model = BlogTagModel
    fields = '__all__'
    template_name = 'blog/post/detail.html'
    context_object_name = "post"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context
        
        
class BlogPostUpdateView(SuccessMessageMixin, UpdateView):
    model = BlogPostModel
    form_class = BlogPostForm
    template_name = template_name = 'blog/post/edit.html'
    success_message = 'Blog Post Successfully Updated'

    def get_success_url(self):
        return reverse('blog_post_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class BlogPostDeleteView(DeleteView):
    model = BlogPostModel
    template_name = 'blog/post/delete.html'
    context_object_name = "post"

    def get_success_url(self):
        return reverse('blog_post_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context
        
        
class BlogCommentCreateView(SuccessMessageMixin, CreateView):
    model = BlogCommentModel
    form_class = BlogCommentForm
    template_name = 'blog/comment/index.html'
    success_message = 'Comment Added Successfully'

    def get_success_url(self):
         return reverse('blog_detail', kwargs={'slug': self.object.post.slug})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class BlogCommentListView(ListView):
    model = BlogCommentModel
    fields = '__all__'
    template_name = 'blog/comment/index.html'
    context_object_name = "comment_list"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = BlogCommentForm()
        return context


class BlogCommentDetailView(LoginRequiredMixin, DetailView):
    model = BlogCommentModel
    fields = '__all__'
    template_name = 'blog/comment/detail.html'
    context_object_name = "comment"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context
        
        
class BlogCommentUpdateView(SuccessMessageMixin, UpdateView):
    model = BlogCommentModel
    form_class = BlogCommentForm
    template_name = template_name = 'blog/comment/edit.html'
    success_message = 'Comment Successfully Updated'

    def get_success_url(self):
        return reverse('blog_comment_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class BlogCommentDeleteView(DeleteView):
    model = BlogCommentModel
    template_name = 'blog/comment/delete.html'
    context_object_name = "comment"

    def get_success_url(self):
        return reverse('blog_comment_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context
        
        
class BlogResponseCreateView(SuccessMessageMixin, CreateView):
    model = BlogResponseModel
    form_class = BlogResponseForm
    template_name = 'blog/response/index.html'
    success_message = 'Response Added Successfully'

    def get_success_url(self):
        return reverse('blog_response_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class BlogResponseListView(ListView):
    model = BlogResponseModel
    fields = '__all__'
    template_name = 'blog/response/index.html'
    context_object_name = "response_list"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = BlogResponseForm()
        return context


class BlogResponseDetailView(LoginRequiredMixin, DetailView):
    model = BlogResponseModel
    fields = '__all__'
    template_name = 'blog/response/detail.html'
    context_object_name = "response"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context
        
        
class BlogResponseUpdateView(SuccessMessageMixin, UpdateView):
    model = BlogResponseModel
    form_class = BlogResponseForm
    template_name = template_name = 'blog/response/index.html'
    success_message = 'Response Successfully Updated'

    def get_success_url(self):
        return reverse('blog_response_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context



class BlogResponseDeleteView(DeleteView):
    model = BlogResponseModel
    template_name = 'blog/response/delete.html'
    context_object_name = "response"

    def get_success_url(self):
        return reverse('blog_response_index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context

from django.urls import path
from blog.views import *


urlpatterns = [
    path('category/register', BlogCategoryCreateView.as_view(), name='blog_category_create'),
    path('category/index', BlogCategoryListView.as_view(), name='blog_category_index'),
    path('category/<int:pk>/edit', BlogCategoryUpdateView.as_view(), name='blog_category_edit'),
    path('category/<int:pk>/detail', BlogCategoryDetailView.as_view(), name='blog_category_detail'),
    path('category/<int:pk>/delete', BlogCategoryDeleteView.as_view(), name='blog_category_delete'),
    
    
    path('tag/register', BlogTagCreateView.as_view(), name='blog_tag_create'),
    path('tag/index', BlogTagListView.as_view(), name='blog_tag_index'),
    path('tag/<int:pk>/edit', BlogTagUpdateView.as_view(), name='blog_tag_edit'),
    path('tag/<int:pk>/detail', BlogTagDetailView.as_view(), name='blog_tag_detail'),
    path('tag/<int:pk>/delete', BlogTagDeleteView.as_view(), name='blog_tag_delete'),
    
    
    path('ads/register', AdsCreateView.as_view(), name='blog_ads_create'),
    path('ads/index', AdsListView.as_view(), name='blog_ads_index'),
    path('ads/<int:pk>/edit', AdsUpdateView.as_view(), name='blog_ads_edit'),
    path('ads/<int:pk>/detail', AdsDetailView.as_view(), name='blog_ads_detail'),
    path('ads/<int:pk>/delete', AdsDeleteView.as_view(), name='blog_ads_delete'),
    
    
    path('post/register', BlogPostCreateView.as_view(), name='blog_post_create'),
    path('post/index', BlogPostListView.as_view(), name='blog_post_index'),
    path('post/<int:pk>/edit', BlogPostUpdateView.as_view(), name='blog_post_edit'),
    path('post/<int:pk>/detail', BlogPostDetailView.as_view(), name='blog_post_detail'),
    path('post/<int:pk>/delete', BlogPostDeleteView.as_view(), name='blog_post_delete'),


    path('post/comment/register', BlogCommentCreateView.as_view(), name='blog_comment_create'),
    path('post/comment/index', BlogCommentListView.as_view(), name='blog_comment_index'),
    path('post/comment/<int:pk>/edit', BlogCommentUpdateView.as_view(), name='blog_comment_edit'),
    path('post/comment/<int:pk>/detail', BlogCommentDetailView.as_view(), name='blog_comment_detail'),
    path('post/comment/<int:pk>/delete', BlogCommentDeleteView.as_view(), name='blog_comment_delete'),

]


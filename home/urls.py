from django.urls import path
from home.views import *
from site_admin.views import send_admin_mail
from order.views import PayWithPaystackView

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('buy-right/guide', WeightSelectView.as_view(), name='select_weight'),
    path('shop/buy-right/<str:weight>', ShopByWeightView.as_view(), name='shop_by_weight'),
    path('shop/<str:filter>', ShopView.as_view(), name='shop'),
    path('shop/search/<str:search>', ShopSearchView.as_view(), name='search'),
    path('shop/product/pre-search', pre_search_view, name='pre-search'),
    path('shop/product/<slug:slug>/<int:pk>/detail', ShopDetailView.as_view(), name='shop-detail'),
    path('about', AboutPageView.as_view(), name='about'),
    path('contact-us', ContactView.as_view(), name='contact'),
    path('return-policy', ReturnPolicyView.as_view(), name='return_policy'),
    path('message/send', send_admin_mail, name='send_admin_mail'),
    path('blog/', BlogHomeView.as_view(), name='blog'),
    path('blog/<str:slug>', BlogDetailView.as_view(), name='blog_detail'),

    path('blog/category/<str:category>', CategoryBlogView.as_view(), name='category_blog'),
    path('blog/tag/<str:tag>', TagBlogView.as_view(), name='tag_blog'),
    path('blog/post/pre-search', blog_pre_search_view, name='blog_pre_search'),
    path('blog/search/<str:search>', BlogSearchView.as_view(), name='blog_search'),
    
]


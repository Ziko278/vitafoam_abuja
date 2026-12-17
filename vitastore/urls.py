from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.sitemaps.views import sitemap
from django.http import HttpResponse
from django.contrib.sitemaps import Sitemap
from catalog.models import ProductModel, CategoryModel
from blog.models import BlogPostModel


class ProductSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        return ProductModel.objects.all()

    def location(self, obj):
        from catalog.models import ProductVariantModel
        variant = ProductVariantModel.objects.filter(product=obj).order_by('price').first()
        if variant:
            return f'/shop/product/{variant.slug}/{variant.id}/detail'
        return '/'

    def lastmod(self, obj):
        return None


class CategorySitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.7

    def items(self):
        return CategoryModel.objects.all()

    def location(self, obj):
        return f'/shop/{obj.title}'


class BlogSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.6

    def items(self):
        try:
            return BlogPostModel.objects.all()
        except Exception:
            return []

    def location(self, obj):
        return f'/blog/{obj.slug}'


class StaticSitemap(Sitemap):
    changefreq = 'monthly'
    priority = 0.5

    def items(self):
        return ['/', '/shop/all', '/about', '/contact-us', '/return-policy', '/blog/', '/buy-right/guide']

    def location(self, item):
        return item


sitemaps = {
    'products': ProductSitemap,
    'categories': CategorySitemap,
    'blog': BlogSitemap,
    'static': StaticSitemap,
}


def robots_txt(request):
    content = """User-agent: *
Allow: /
Disallow: /vitastore/admin/
Disallow: /admin/
Disallow: /order/cart
Disallow: /order/cart/
Disallow: /order/cart/check-out

Sitemap: https://www.vitafoamabuja.com.ng/sitemap.xml
"""
    return HttpResponse(content, content_type='text/plain')


urlpatterns = [
    path('', include('home.urls')),
    path('vitastore/admin/', include('site_admin.urls')),
    path('vitastore/admin/setup/', include('site_setup.urls')),
    path('catalog/', include('catalog.urls')),
    path('vitastore/blog/', include('blog.urls')),
    path('order/', include('order.urls')),
    path('admin/', admin.site.urls),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('robots.txt', robots_txt),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
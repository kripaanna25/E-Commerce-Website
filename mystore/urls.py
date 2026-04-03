from django.contrib import admin
from django.urls import path
from shop.views import home, add_to_cart, cart, increase_quantity, decrease_quantity, remove_from_cart, wishlist, add_to_wishlist, remove_from_wishlist

# 👇 ADD THESE
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('add/<int:id>/', add_to_cart, name='add_to_cart'),
    path('cart/', cart, name='cart'),
    path('increase/<int:id>/', increase_quantity, name='increase'),
    path('decrease/<int:id>/', decrease_quantity, name='decrease'),
    path('remove/<int:id>/', remove_from_cart, name='remove'),
    path('wishlist/', wishlist, name='wishlist'),
    path('wishlist/add/<int:id>/', add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/remove/<int:id>/', remove_from_wishlist, name='remove_from_wishlist'),
]


urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
from django.urls import path

from .catalog import pages
from .views import product_page

urlpatterns = [path(route, product_page, kwargs) for route, kwargs in pages()]

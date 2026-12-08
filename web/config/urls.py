from django.conf import settings
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path(f"{settings.DJANGO_ADMIN_PATH}/", admin.site.urls),
    path("", include("apps.core.urls")),
    path("", include("apps.servicios.urls")),
    path("casos/", include("apps.casos.urls")),
    path("contacto/", include("apps.contacto.urls")),
]

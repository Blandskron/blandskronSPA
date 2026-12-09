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

handler403 = "apps.core.views.error_403"
handler404 = "apps.core.views.error_404"
handler500 = "apps.core.views.error_500"

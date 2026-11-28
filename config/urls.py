from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("products.urls")),
    # Adds the Login button to the browsable API
    path("api-auth/", include("rest_framework.urls")),
]

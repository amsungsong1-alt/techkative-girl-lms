from django.contrib import admin
from django.urls import include, path

from core import views

urlpatterns = [
    path("", views.home, name="home"),
    path("healthz", views.healthz, name="healthz"),
    path("ui/", include("talk_ui.urls")),
    path("admin/", admin.site.urls),
]

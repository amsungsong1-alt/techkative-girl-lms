from django.urls import path

from . import views

app_name = "talk_ui"

urlpatterns = [
    path("gallery", views.gallery, name="gallery"),
    path("display", views.display_settings, name="display_settings"),
    path("preferences", views.set_preferences, name="preferences"),
]

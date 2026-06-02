from django.urls import path

from . import views


urlpatterns = [
    path("", views.productos_nike, name="productos_nike"),
]

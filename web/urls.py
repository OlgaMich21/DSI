from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("login/", views.login, name="login"),
    path("salir/", views.salir, name="salir"),
    path("panel/", views.panel, name="panel"),
    path("panel/eliminar/<int:pk>/", views.eliminar_evaluacion, name="eliminar_evaluacion"),
]
from django.urls import path
from .views import MascotasCreateView

urlpatterns = [
    path("crear-mascotas/",MascotasCreateView.as_view()),
]
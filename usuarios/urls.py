from django.urls import path
from .views import UsuarioCreateView, UsuarioLoginView

urlpatterns = [
    path("crear-usuario/",UsuarioCreateView.as_view()),
    path("login/",UsuarioLoginView.as_view()),
]
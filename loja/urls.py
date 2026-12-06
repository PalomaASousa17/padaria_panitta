from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('fazer-pedido/', views.fazer_pedido, name='fazer_pedido'),
]
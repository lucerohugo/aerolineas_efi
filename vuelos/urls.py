from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_vuelos, name='lista_vuelos'),
    path('<int:vuelo_id>/', views.detalle_vuelo, name='detalle_vuelo'),
    path('<int:vuelo_id>/asientos/', views.vista_asientos, name='vista_asientos'),
    path('<int:vuelo_id>/asientos/<int:asiento_id>/reservar/', views.reservar_asiento, name='reservar_asiento'),

]

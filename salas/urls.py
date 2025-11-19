from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_salas, name='lista_salas'),
    path('reservar/<int:sala_id>/', views.crear_reserva, name='crear_reserva'),
    path('liberar/<int:sala_id>/', views.liberar_sala, name='liberar_sala'),
]
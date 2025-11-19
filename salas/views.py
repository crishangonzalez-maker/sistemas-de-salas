from django.shortcuts import render, redirect
from .models import Sala, Reserva
from django.utils import timezone

def lista_salas(request):
    salas = Sala.objects.all()
    return render(request, 'salas/lista.html', {'salas': salas})

def crear_reserva(request, sala_id):
    sala = Sala.objects.get(id=sala_id)
    
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        Reserva.objects.create(
            nombre_persona=nombre,
            sala=sala,
            fecha_inicio=timezone.now()
        )
        sala.disponible = False
        sala.save()
        return redirect('lista_salas')
    
    return render(request, 'salas/reservar.html', {'sala': sala})

def liberar_sala(request, sala_id):
    sala = Sala.objects.get(id=sala_id)
    sala.disponible = True
    sala.save()
    return redirect('lista_salas')
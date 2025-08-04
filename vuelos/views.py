from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.utils.crypto import get_random_string
from django.utils import timezone
from django.db import transaction
from gestion.models import Pasajero, Reserva, Boleto, Asiento, Vuelo
from .forms import PasajeroForm

def reservar_asiento(request, vuelo_id, asiento_id):
    vuelo = get_object_or_404(Vuelo, id=vuelo_id)
    asiento = get_object_or_404(Asiento, id=asiento_id, avion=vuelo.avion)

    if asiento.estado != 'disponible':
        messages.error(request, 'El asiento no está disponible.')
        return redirect('vista_asientos', vuelo_id=vuelo.id)

    if request.method == 'POST':
        form = PasajeroForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                doc = form.cleaned_data['documento']
                pasajero, _ = Pasajero.objects.get_or_create(documento=doc, defaults=form.cleaned_data)

                if Reserva.objects.filter(vuelo=vuelo, pasajero=pasajero).exists():
                    messages.error(request, 'Este pasajero ya tiene una reserva para este vuelo.')
                    return redirect('vista_asientos', vuelo_id=vuelo.id)

                reserva = Reserva.objects.create(
                    vuelo=vuelo,
                    pasajero=pasajero,
                    asiento=asiento,
                    estado='confirmada',
                    fecha_reserva=timezone.now(),
                    precio=vuelo.precio_base,
                    codigo_reserva=get_random_string(8).upper()
                )

                asiento.estado = 'reservado'
                asiento.save()

                Boleto.objects.create(
                    reserva=reserva,
                    codigo_barra=get_random_string(12).upper(),
                    fecha_emision=timezone.now(),
                    estado='activo'
                )

                messages.success(request, f'¡Reserva confirmada! Código: {reserva.codigo_reserva}')
                return redirect('detalle_vuelo', vuelo_id=vuelo.id)
    else:
        form = PasajeroForm()

    return render(request, 'vuelos/reservar_asiento.html', {
        'vuelo': vuelo,
        'asiento': asiento,
        'pasajero_form': form
    })

def vista_asientos(request, vuelo_id):
    vuelo = get_object_or_404(Vuelo, id=vuelo_id)
    asientos = Asiento.objects.filter(avion=vuelo.avion).order_by('fila', 'columna')

    return render(request, 'vuelos/vista_asientos.html', {
        'vuelo': vuelo,
        'asientos': asientos
    })

def detalle_vuelo(request, vuelo_id):
    vuelo = get_object_or_404(Vuelo, id=vuelo_id)
    asientos = Asiento.objects.filter(avion=vuelo.avion).order_by('fila', 'columna')

    return render(request, 'vuelos/detalle_vuelo.html', {
        'vuelo': vuelo,
        'asientos': asientos
    })

def lista_vuelos(request):
    vuelos = Vuelo.objects.all().order_by('fecha_salida')

    return render(request, 'vuelos/lista_vuelos.html', {
        'vuelos': vuelos
    })

def base(request):
    return render(request, 'vuelos/base.html', {
        'title': 'Bienvenido a la Aerolínea'
    })
def error_404_view(request, exception):
    return render(request, 'vuelos/404.html', status=404)


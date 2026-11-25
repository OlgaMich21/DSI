from django.shortcuts import render
from .evaluador_difuso import evaluar_compra


def inicio(request):
    return render(request, 'web/inicio.html')


def login(request):
    return render(request, 'web/login.html')


def panel(request):
    entradas = {
        'concepto': '',
        'monto': 0.0,
        'categoria': 'Educación / Salud',
        'urgencia': 5,
        'linea_credito': 10000.0,
        'saldo_disponible': 6500.0,
    }
    salidas = None

    if request.method == 'POST':
        entradas['concepto'] = request.POST.get('concepto', '').strip()
        entradas['monto'] = float(request.POST.get('monto', 0) or 0)
        entradas['categoria'] = request.POST.get('categoria', 'General')
        entradas['urgencia'] = int(request.POST.get('urgencia', 5) or 5)
        entradas['linea_credito'] = float(request.POST.get('linea_credito', 10000) or 10000)
        entradas['saldo_disponible'] = float(request.POST.get('saldo_disponible', 6500) or 6500)

        salidas = evaluar_compra(entradas)

    contexto = {
        'usuarios': 1248,
        'ventas': 84300,
        'entradas': entradas,
        'salidas': salidas,
    }
    return render(request, 'web/panel.html', contexto)
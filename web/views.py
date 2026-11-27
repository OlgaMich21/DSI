from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .evaluador_difuso import evaluar_compra
from .models import EvaluacionCompra


def inicio(request):
    return render(request, "web/inicio.html")


def login(request):
    if request.user.is_authenticated:
        return redirect("panel")

    error = None
    if request.method == "POST":
        usuario = request.POST.get("usuario")
        password = request.POST.get("password")
        user = authenticate(request, username=usuario, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect("panel")
        error = "Usuario o contraseña incorrectos."

    return render(request, "web/login.html", {"error": error})


def registro(request):
    if request.user.is_authenticated:
        return redirect("panel")

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect("panel")
    else:
        form = UserCreationForm()

    return render(request, "web/registro.html", {"form": form})


def salir(request):
    auth_logout(request)
    return redirect("login")


@login_required
def panel(request):
    entradas = {
        "concepto": "",
        "monto": 0.0,
        "categoria": "Educación / Salud",
        "urgencia": 5,
        "linea_credito": 10000.0,
        "saldo_disponible": 6500.0,
    }
    salidas = None

    if request.method == "POST":
        entradas["concepto"] = request.POST.get("concepto", "").strip()
        entradas["monto"] = float(request.POST.get("monto", 0) or 0)
        entradas["categoria"] = request.POST.get("categoria", "General")
        entradas["urgencia"] = int(request.POST.get("urgencia", 5) or 5)
        entradas["linea_credito"] = float(request.POST.get("linea_credito", 10000) or 10000)
        entradas["saldo_disponible"] = float(request.POST.get("saldo_disponible", 6500) or 6500)

        salidas = evaluar_compra(entradas)

        EvaluacionCompra.objects.create(
            concepto=entradas["concepto"] or "Compra sin concepto",
            monto=entradas["monto"],
            categoria=entradas["categoria"],
            urgencia=entradas["urgencia"],
            linea_credito=entradas["linea_credito"],
            saldo_disponible=entradas["saldo_disponible"],
            impacto_credito_pct=salidas["impacto_credito_pct"],
            puntaje_difuso=salidas["puntaje_difuso"],
            clasificacion=salidas["clasificacion"],
            color=salidas["color"],
            recomendacion=salidas["recomendacion"],
        )

    historial = EvaluacionCompra.objects.all()[:10]

    contexto = {
        "usuarios": EvaluacionCompra.objects.count(),
        "ventas": 84300,
        "entradas": entradas,
        "salidas": salidas,
        "historial": historial,
    }
    return render(request, "web/panel.html", contexto)


@login_required
@require_POST
def eliminar_evaluacion(request, pk):
    evaluacion = get_object_or_404
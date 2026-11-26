from django.contrib import admin
from .models import EvaluacionCompra


@admin.register(EvaluacionCompra)
class EvaluacionCompraAdmin(admin.ModelAdmin):
    list_display = ("id", "concepto", "monto", "categoria", "puntaje_difuso", "clasificacion", "creado_en")
    list_filter = ("clasificacion", "categoria")
    search_fields = ("concepto",)
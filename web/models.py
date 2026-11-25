from django.db import models


class EvaluacionCompra(models.Model):
    concepto = models.CharField(max_length=120)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.CharField(max_length=80)
    urgencia = models.IntegerField()
    linea_credito = models.DecimalField(max_digits=10, decimal_places=2)
    saldo_disponible = models.DecimalField(max_digits=10, decimal_places=2)
    impacto_credito_pct = models.FloatField()
    puntaje_difuso = models.IntegerField()
    clasificacion = models.CharField(max_length=40)
    color = models.CharField(max_length=20, default="secondary")
    recomendacion = models.TextField()
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado_en"]

    def __str__(self):
        return f"{self.concepto} - {self.clasificacion} ({self.puntaje_difuso}/100)"
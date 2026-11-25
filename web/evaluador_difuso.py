def _triangular(x: float, a: float, b: float, c: float) -> float:
    if x <= a or x >= c:
        return 0.0
    if x == b:
        return 1.0
    if x < b:
        return (x - a) / (b - a)
    return (c - x) / (c - b)


def _trapezoidal(x: float, a: float, b: float, c: float, d: float) -> float:
    if x <= a or x >= d:
        return 0.0
    if b <= x <= c:
        return 1.0
    if x < b:
        return (x - a) / (b - a)
    return (d - x) / (d - c)


def evaluar_compra(entradas: dict) -> dict:
    """
    Recibe un diccionario con las ENTRADAS de la compra y el crédito,
    y devuelve SIEMPRE un diccionario con las SALIDAS del sistema difuso.
    """
    monto = float(entradas.get("monto", 0.0) or 0.0)
    saldo_disponible = float(entradas.get("saldo_disponible", 0.0) or 0.0)
    urgencia = max(1, min(10, int(entradas.get("urgencia", 5) or 5)))
    categoria = str(entradas.get("categoria", "General")).strip()

    if saldo_disponible <= 0 or monto > saldo_disponible:
        return {
            "clasificacion": "Sin Saldo Suficiente",
            "color": "danger",
            "puntaje_difuso": 0,
            "impacto_credito_pct": 100.0,
            "recomendacion": "El monto supera el saldo disponible actual en tu línea de crédito.",
            "detalle": None,
        }

    impacto_pct = round((monto / saldo_disponible) * 100.0, 2)

    urg_baja = _trapezoidal(urgencia, 1, 1, 3, 5)
    urg_media = _triangular(urgencia, 3, 5.5, 8)
    urg_alta = _trapezoidal(urgencia, 6, 8, 10, 10)

    imp_bajo = _trapezoidal(impacto_pct, 0, 0, 20, 40)
    imp_medio = _triangular(impacto_pct, 25, 50, 75)
    imp_alto = _trapezoidal(impacto_pct, 60, 80, 100, 100)

    w_necesaria = max(
        min(urg_alta, imp_bajo),
        min(urg_alta, imp_medio),
        min(urg_media, imp_bajo),
    )
    w_dudosa = max(
        min(urg_alta, imp_alto),
        min(urg_media, imp_medio),
        min(urg_baja, imp_bajo),
    )
    w_innecesaria = max(
        min(urg_baja, imp_medio),
        min(urg_baja, imp_alto),
        min(urg_media, imp_alto),
    )

    ajuste = 0.0
    cat_lower = categoria.lower()
    if "educación" in cat_lower or "educacion" in cat_lower or "salud" in cat_lower:
        ajuste = 8.0
    elif "entretenimiento" in cat_lower or "ocio" in cat_lower:
        ajuste = -8.0

    denominador = w_necesaria + w_dudosa + w_innecesaria
    puntaje_raw = (
        50.0
        if denominador == 0
        else (w_necesaria * 85.0 + w_dudosa * 50.0 + w_innecesaria * 15.0) / denominador
    )
    puntaje = int(round(max(0.0, min(100.0, puntaje_raw + ajuste))))

    if puntaje >= 65:
        clasificacion = "Compra Necesaria"
        color = "success"
        recomendacion = "La urgencia y el impacto frente a tu crédito son favorables."
    elif puntaje >= 35:
        clasificacion = "Compra Dudosa"
        color = "warning"
        recomendacion = "Conviene analizar si puedes aplazar la compra o reducir su impacto."
    else:
        clasificacion = "Compra Innecesaria"
        color = "danger"
        recomendacion = "Baja urgencia o alto consumo de tu saldo disponible; se recomienda evitarla."

    return {
        "clasificacion": clasificacion,
        "color": color,
        "puntaje_difuso": puntaje,
        "impacto_credito_pct": impacto_pct,
        "recomendacion": recomendacion,
        "detalle": {
            "urgencia": urgencia,
            "ajuste_categoria": ajuste,
            "peso_necesaria": round(w_necesaria, 2),
            "peso_dudosa": round(w_dudosa, 2),
            "peso_innecesaria": round(w_innecesaria, 2),
        },
    }


if __name__ == "__main__":
    print("=== ENTRADAS DEL SISTEMA ===")
    entradas = {
        "concepto": input("Concepto de compra: ").strip() or "Compra de prueba",
        "monto": float(input("Monto de la compra ($ MXN): ")),
        "categoria": input("Categoría (Educación/Salud, Alimentación, Entretenimiento, etc.): ").strip(),
        "urgencia": int(input("Nivel de urgencia (1 al 10): ")),
        "linea_credito": float(input("Línea de crédito total ($ MXN): ")),
        "saldo_disponible": float(input("Saldo disponible ($ MXN): ")),
    }

    salidas = evaluar_compra(entradas)

    print("\n=== SALIDAS DEL SISTEMA ===")
    print(f"Concepto:                 {entradas['concepto']}")
    print(f"Clasificación (Semáforo): {salidas['clasificacion']}")
    print(f"Puntaje difuso:           {salidas['puntaje_difuso']}/100")
    print(f"Impacto en crédito:       {salidas['impacto_credito_pct']}%")
    print(f"Recomendación:            {salidas['recomendacion']}")
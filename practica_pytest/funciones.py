def calcular_consumo(vatios, horas):
    """Devuelve el consumo de un aparato en kWh."""
    return round(vatios * horas / 1000, 2)
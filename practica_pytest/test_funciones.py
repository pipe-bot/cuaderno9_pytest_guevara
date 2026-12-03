from funciones import calcular_consumo


def test_consumo_normal():
    # Preparar
    vatios = 100
    horas = 5
    # Actuar
    resultado = calcular_consumo(vatios, horas)
    # Afirmar
    assert resultado == 0.5
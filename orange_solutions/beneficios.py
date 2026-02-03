# beneficios.py

def determinar_beneficios(antiguedad):
    """
    Determina los beneficios asignados a un empleado según su antigüedad.

    Args:
        antiguedad (int): La antigüedad del empleado en años.

    Returns:
        list: Una lista de cadenas que describen los beneficios asignados.
              Retorna ['Ninguno'] si no aplica ningún beneficio.
    """
    if not isinstance(antiguedad, int) or antiguedad < 0:
        raise ValueError("La antigüedad debe ser un número entero no negativo.")

    beneficios = []
    if antiguedad >= 5:
        beneficios.append("Bono anual")
    if antiguedad >= 3:
        beneficios.append("5 días adicionales de vacaciones")

    return beneficios if beneficios else ["Ninguno"]
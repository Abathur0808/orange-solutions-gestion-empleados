# calculadora_antiguedad.py
from datetime import datetime

def calcular_antiguedad(fecha_ingreso, fecha_actual=None):
    """
    Calcula la antigüedad de un empleado en años completos.

    Args:
        fecha_ingreso (datetime): La fecha en que el empleado ingresó a la empresa.
        fecha_actual (datetime, optional): La fecha actual para el cálculo.
                                           Por defecto, usa la fecha y hora actual del sistema.

    Returns:
        int: La antigüedad del empleado en años.
    """
    if not isinstance(fecha_ingreso, datetime):
        raise ValueError("La fecha de ingreso debe ser un objeto datetime.")
    if fecha_actual is not None and not isinstance(fecha_actual, datetime):
        raise ValueError("La fecha actual debe ser un objeto datetime o None.")

    if fecha_actual is None:
        fecha_actual = datetime.now()

    # Calcular la diferencia de años. Se ajusta si aún no se ha cumplido el aniversario.
    antiguedad = fecha_actual.year - fecha_ingreso.year
    if (fecha_actual.month < fecha_ingreso.month) or \
       (fecha_actual.month == fecha_ingreso.month and fecha_actual.day < fecha_ingreso.day):
        antiguedad -= 1

    return max(0, antiguedad) # Asegura que la antigüedad no sea negativa
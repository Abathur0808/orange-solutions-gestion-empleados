# empleado.py
from datetime import datetime

class Empleado:
    """
    Representa a un empleado con su nombre, salario y fecha de ingreso.
    """
    def __init__(self, nombre, salario, fecha_ingreso):
        if not isinstance(nombre, str) or not nombre:
            raise ValueError("El nombre del empleado debe ser una cadena no vacía.")
        if not isinstance(salario, (int, float)) or salario <= 0:
            raise ValueError("El salario debe ser un número positivo.")
        if not isinstance(fecha_ingreso, datetime):
            raise ValueError("La fecha de ingreso debe ser un objeto datetime.")

        self.nombre = nombre
        self.salario = salario
        self.fecha_ingreso = fecha_ingreso

    def __str__(self):
        return f"Empleado: {self.nombre}, Salario: ${self.salario:,.2f}"

    def obtener_nombre(self):
        return self.nombre

    def obtener_salario(self):
        return self.salario

    def obtener_fecha_ingreso(self):
        return self.fecha_ingreso

    def to_dict(self):
        """
        Convierte los datos del empleado a un diccionario.
        """
        return {
            "nombre": self.nombre,
            "salario": self.salario,
            "fecha_ingreso": self.fecha_ingreso.strftime("%Y-%m-%d")
        }
# main.py
from datetime import datetime
# Importaciones desde el paquete orange_solutions
from orange_solutions.empleado import Empleado
from orange_solutions.calculadora_antiguedad import calcular_antiguedad
from orange_solutions.beneficios import determinar_beneficios

def ejecutar_sistema():
    """
    Función principal para ejecutar el sistema de gestión de empleados.
    """
    print("--- Sistema de Gestión de Empleados Orange Solutions ---")
    print("-----------------------------------------------------")

    # --- Datos de prueba con fechas ajustadas para el cálculo de antigüedad en 2025 ---
    # La fecha actual se asume como 11 de julio de 2025 para fines de prueba.

    # Empleado 1: María García
    # Fecha de ingreso: 20 de marzo de 2019
    # Antigüedad a 11/07/2025: 6 años (2019 -> 2025, marzo a julio, ya pasó el aniversario)
    # Beneficios esperados: Bono anual, 5 días adicionales de vacaciones
    nombre_empleado_1 = "María García"
    salario_empleado_1 = 60000
    fecha_ingreso_empleado_1 = datetime(2019, 3, 20)

    # Empleado 2: Juan Pérez
    # Fecha de ingreso: 15 de enero de 2022
    # Antigüedad a 11/07/2025: 3 años (2022 -> 2025, enero a julio, ya pasó el aniversario)
    # Beneficios esperados: 5 días adicionales de vacaciones
    nombre_empleado_2 = "Juan Pérez"
    salario_empleado_2 = 75000
    fecha_ingreso_empleado_2 = datetime(2022, 1, 15)

    # Empleado 3: Ana López
    # Fecha de ingreso: 1 de junio de 2024
    # Antigüedad a 11/07/2025: 1 año (2024 -> 2025, junio a julio, ya pasó el aniversario)
    # Beneficios esperados: Ninguno
    nombre_empleado_3 = "Ana López"
    salario_empleado_3 = 45000
    fecha_ingreso_empleado_3 = datetime(2024, 6, 1)

    # Empleado 4: Pedro Gómez
    # Fecha de ingreso: 5 de octubre de 2015
    # Antigüedad a 11/07/2025: 9 años (2015 -> 2025, octubre a julio, aún no pasa el aniversario 2025)
    # Beneficios esperados: Bono anual, 5 días adicionales de vacaciones
    nombre_empleado_4 = "Pedro Gómez"
    salario_empleado_4 = 90000
    fecha_ingreso_empleado_4 = datetime(2015, 10, 5)

    empleados = [
        Empleado(nombre_empleado_1, salario_empleado_1, fecha_ingreso_empleado_1),
        Empleado(nombre_empleado_2, salario_empleado_2, fecha_ingreso_empleado_2),
        Empleado(nombre_empleado_3, salario_empleado_3, fecha_ingreso_empleado_3),
        Empleado(nombre_empleado_4, salario_empleado_4, fecha_ingreso_empleado_4),
    ]

    # Para asegurar que la antigüedad se calcula con una fecha específica de prueba (11 de julio de 2025)
    # y no con la fecha actual del sistema al momento de ejecutar, podemos pasarla explícitamente.
    # En un escenario real, 'datetime.now()' sería suficiente.
    fecha_para_prueba_antiguedad = datetime(2025, 7, 11)

    for i, empleado in enumerate(empleados):
        print(f"\n--- Procesando Empleado {i+1} ---")
        try:
            # Calcular antigüedad, pasando la fecha de prueba si es necesario para resultados consistentes
            antiguedad = calcular_antiguedad(empleado.obtener_fecha_ingreso(), fecha_actual=fecha_para_prueba_antiguedad)

            # Determinar beneficios
            beneficios_asignados = determinar_beneficios(antiguedad)

            # Mostrar resultados
            print(f"{empleado}, Antigüedad: {antiguedad} años, Beneficios Asignados: {', '.join(beneficios_asignados)}")
        except ValueError as e:
            print(f"Error al procesar empleado {empleado.obtener_nombre()}: {e}")

    print("\n-----------------------------------------------------")
    print("--- Fin del Sistema ---")

if __name__ == "__main__":
    ejecutar_sistema()
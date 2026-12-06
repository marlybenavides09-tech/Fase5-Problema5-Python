# Problema 5 -
# Nombre del estudiante: Marli Torres Benavidez
# Grupo: 213022_733
# Programa: Ingeniería de Sistemas

"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 5: Horas semanales trabajadas y clasificación de la jornada laboral

Descripción:
    Una matriz registra las horas trabajadas por un equipo durante la semana
    con el formato:
        [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    El programa calcula el total de horas semanales de cada recurso y clasifica
    su jornada laboral:
        - Total > 40 horas  -> "Sobretiempo"
        - Total <= 40 horas -> "Horario estándar"
"""

# ---------------------------------------------------------------------------
# CONSTANTES
# ---------------------------------------------------------------------------
UMBRAL_HORAS_SEMANALES = 40          # Límite de la jornada semanal estándar
CLASIFICACION_SOBRETIEMPO = "Sobretiempo"
CLASIFICACION_ESTANDAR = "Horario estándar"
ENCABEZADO = ["Recurso", "Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]


# ---------------------------------------------------------------------------
# DATOS INICIALES (matriz de 4 recursos)
# Formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
# ---------------------------------------------------------------------------
horas_equipo = [
    ["Ana Torres",      8, 8, 8, 8, 8],      # 40 -> Horario estándar (no excede)
    ["Carlos Ramírez",  9, 10, 9, 8, 7],     # 43 -> Sobretiempo
    ["Laura Gómez",     7, 8, 6, 8, 7.5],    # 36.5 -> Horario estándar
    ["Pedro Martínez",  10, 9, 10, 9, 8],    # 46 -> Sobretiempo
]


# ---------------------------------------------------------------------------
# FUNCIONES
# ---------------------------------------------------------------------------
def calcular_total_y_clasificar(fila):
    """
    Calcula la suma total de horas semanales de un recurso y clasifica
    su jornada laboral.

    Parámetros:
        fila (list): [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

    Retorna:
        tuple: (total_horas, clasificacion)
    """
    total = 0
    # Estructura repetitiva: se recorren las horas de cada día (desde la
    # posición 1, porque la posición 0 es el nombre del recurso).
    for i in range(1, len(fila)):
        total += fila[i]

    # Estructura de control: clasificación de la jornada.
    if total > UMBRAL_HORAS_SEMANALES:
        clasificacion = CLASIFICACION_SOBRETIEMPO
    else:
        clasificacion = CLASIFICACION_ESTANDAR

    return total, clasificacion


def validar_matriz(matriz):
    """
    Verifica que cada fila tenga nombre y 5 valores numéricos no negativos
    (uno por día laborable).

    Retorna:
        bool: True si la matriz es válida, False en caso contrario.
    """
    for fila in matriz:
        if len(fila) != 6:
            print(f"Error: la fila {fila} no tiene el formato esperado (6 columnas).")
            return False
        for i in range(1, 6):
            if not isinstance(fila[i], (int, float)) or fila[i] < 0:
                print(f"Error: valor de horas inválido en la fila de {fila[0]}: {fila[i]}")
                return False
    return True


def formatear_horas(valor):
    """Muestra las horas sin decimales si son enteras (40 en lugar de 40.0)."""
    if valor == int(valor):
        return str(int(valor))
    return f"{valor:.1f}"


def mostrar_informe(matriz):
    """Imprime el informe con nombre, total de horas y clasificación."""
    linea = "=" * 62
    print(linea)
    print("   INFORME DE HORAS SEMANALES Y CLASIFICACIÓN DE JORNADA")
    print(linea)
    print(f"{'Recurso':<20}{'Total horas':>12}   {'Clasificación':<18}")
    print("-" * 62)

    cantidad_sobretiempo = 0
    for fila in matriz:
        total, clasificacion = calcular_total_y_clasificar(fila)
        if clasificacion == CLASIFICACION_SOBRETIEMPO:
            cantidad_sobretiempo += 1
        print(f"{fila[0]:<20}{formatear_horas(total):>12}   {clasificacion:<18}")

    print("-" * 62)
    print(f"Recursos evaluados: {len(matriz)}")
    print(f"Recursos en sobretiempo: {cantidad_sobretiempo}")
    print(f"Recursos en horario estándar: {len(matriz) - cantidad_sobretiempo}")
    print(linea)


def main():
    """Función principal del programa."""
    if validar_matriz(horas_equipo):
        mostrar_informe(horas_equipo)


# ---------------------------------------------------------------------------
# PUNTO DE ENTRADA
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    main()


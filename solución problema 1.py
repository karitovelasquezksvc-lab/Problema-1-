"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022)
Problema 1: Nivel de compromiso de sesiones de clientes

Cada fila de la matriz tiene el formato:
    [ID del cliente, Duración de la sesión (segundos), Número de clics]
"""

# ---------------------------------------------------------------
# Constantes (umbrales de la lógica de negocio)
# ---------------------------------------------------------------
DURACION_ALTA = 180   # segundos
CLICS_ALTOS = 8
DURACION_BAJA = 60    # segundos
CLICS_BAJOS = 3


# ---------------------------------------------------------------
# Módulo: clasificación de una sesión
# ---------------------------------------------------------------
def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Bajo' o 'Medio' según duración y número de clics."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


# ---------------------------------------------------------------
# Módulo: informe
# ---------------------------------------------------------------
def mostrar_informe(sesiones):
    """Recorre la matriz y muestra ID del cliente y su clasificación."""
    print("=" * 40)
    print("   INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<12}{'Duración(s)':<14}{'Clics':<8}{'Compromiso'}")
    print("-" * 40)

    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{duracion:<14}{clics:<8}{nivel}")

    print("=" * 40)


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
def main():
    # [ID del cliente, Duración (s), Clics]
    sesiones = [
        [101, 240, 12],  # Alto
        [102, 45, 10],   # Bajo (duración < 60)
        [103, 120, 5],   # Medio
        [104, 200, 2],   # Bajo (clics < 3)
        [105, 300, 8],   # Medio (clics no es > 8)
        [106, 180, 9],   # Medio (duración no es > 180)
        [107, 59, 1],    # Bajo
        [108, 500, 20],  # Alto
    ]

    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()
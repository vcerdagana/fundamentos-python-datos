"""
Calculadora de calificaciones.

Pide el nombre de un estudiante y 3 notas (escala chilena 1.0 a 7.0),
valida cada ingreso y muestra promedio, estado de aprobación (nota mínima 4.0),
mediana, moda y desviación estándar.
"""

import statistics

NOTA_MINIMA = 1.0
NOTA_MAXIMA = 7.0
NOTA_APROBACION = 4.0
CANTIDAD_NOTAS = 3


# Ingreso de datos y validación de notas

def ingresar_datos_de_estudiante():
    print("Calculadora de Calificaciones")
    nombre = input("Ingrese el nombre del estudiante: ").strip()
    notas = []
    for i in range(1, CANTIDAD_NOTAS + 1):
        while True:
            try:
                nota = float(input(f"Ingrese la nota {i} ({NOTA_MINIMA} a {NOTA_MAXIMA}): ").replace(",", "."))
                if NOTA_MINIMA <= nota <= NOTA_MAXIMA:
                    notas.append(nota)
                    break
                print(f"Error: la nota debe estar entre {NOTA_MINIMA} y {NOTA_MAXIMA}.")
            except ValueError:
                print("Error: ingrese una nota válida (por ejemplo, 5.5).")
    return nombre, notas


# Cálculo de promedio y estado de aprobación

def calcular_promedio(notas):
    return sum(notas) / len(notas)


def determinar_estado(promedio):
    return "Aprobado" if promedio >= NOTA_APROBACION else "Reprobado"


# Cálculo de mediana, moda y desviación estándar

def calcular_estadisticas(notas):
    mediana = statistics.median(notas)
    modas = statistics.multimode(notas)
    # Si todas las notas son distintas, no hay un valor que se repita
    moda = None if len(modas) == len(notas) else modas
    desviacion = statistics.stdev(notas)
    return mediana, moda, desviacion


# Resultados finales

def mostrar_resumen(nombre, notas, promedio, estado, estadisticas):
    mediana, moda, desviacion = estadisticas
    moda_texto = "No hay moda" if moda is None else ", ".join(f"{m:.1f}" for m in moda)
    notas_texto = "  ".join(f"{n:.1f}" for n in notas)

    print("\n--- Resumen ---")
    print(f"Estudiante          : {nombre}")
    print(f"Notas ingresadas    : {notas_texto}")
    print(f"Promedio final      : {promedio:.1f}")
    print(f"Estado              : {estado}")
    print(f"Mediana             : {mediana:.1f}")
    print(f"Moda                : {moda_texto}")
    print(f"Desviación estándar : {desviacion:.2f}")


def main():
    nombre, notas = ingresar_datos_de_estudiante()
    promedio = calcular_promedio(notas)
    estado = determinar_estado(promedio)
    estadisticas = calcular_estadisticas(notas)
    mostrar_resumen(nombre, notas, promedio, estado, estadisticas)


if __name__ == "__main__":
    main()

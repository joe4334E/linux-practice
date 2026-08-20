# Programación Básica - Ejercicio 2
# Calcular el promedio de una lista de calificaciones
calificaciones = [85, 92, 78, 90, 88, 76, 95, 89]
promedio = sum(calificaciones) / len(calificaciones)
print(f"El promedio del grupo es: {promedio:.2f}")
if promedio >= 70:
    print("Aprobado")
else:
    print("Reprobado")

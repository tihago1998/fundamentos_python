# Sección 4 - LAB: Variables
#
# Enunciado del laboratorio:
# Juan tenía 3 manzanas, María tenía 5 manzanas y Adán tenía 6 manzanas.
# 1) Crear las variables john, mary y adam con esos valores.
# 2) Imprimir las tres variables en una línea, separadas por coma.
# 3) Crear una variable total_apples igual a la suma de las tres.
# 4) Imprimir el valor de total_apples.
# 5) Experimentar: nuevas variables, más operaciones aritméticas, y
#    combinar una cadena con un entero en la misma línea.

john = 3
mary = 5
adam = 6

print(john, mary, adam, sep=", ")

total_apples = john + mary + adam
print(total_apples)


# ------------------------------------------------------------------
# Experimentar: más variables, más operaciones, combinar texto y números
# ------------------------------------------------------------------
print("Número total de manzanas:", total_apples)

promedio_manzanas = total_apples / 3
print("Promedio de manzanas por persona:", round(promedio_manzanas, 2))

diferencia = adam - john
print("Diferencia entre Adán y Juan:", diferencia)

doble_total = total_apples * 2
print("Si se duplicara la cosecha, habría:", doble_total, "manzanas")

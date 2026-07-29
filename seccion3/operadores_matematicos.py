# Sección 3 - Operadores (herramientas de manipulación de datos)
# Ejercicios de Operadores Matemáticos
#
# Cada expresión se resolvió primero a mano (ver operadores.md, con la
# explicación de la lógica y la jerarquía de prioridades utilizada) y aquí
# se comprueba el resultado con Python.

print("Ejercicio 1:", "5 + 3 * 2", "=", 5 + 3 * 2)
print("Ejercicio 2:", "8 / 2 + 4 * 3", "=", 8 / 2 + 4 * 3)
print("Ejercicio 3:", "(7 + 3) * 2 - 5", "=", (7 + 3) * 2 - 5)
print("Ejercicio 4:", "10 - 4 + 2 * 3", "=", 10 - 4 + 2 * 3)
print("Ejercicio 5:", "(10 / 2) * (3 + 2) - 4", "=", (10 / 2) * (3 + 2) - 4)
print("Ejercicio 6:", "2 + 3 * (4 - 1)", "=", 2 + 3 * (4 - 1))
print("Ejercicio 7:", "5 * 2 ** 3", "=", 5 * 2 ** 3)
print("Ejercicio 8:", "6 + 4 / 2 ** 2", "=", 6 + 4 / 2 ** 2)
print("Ejercicio 9:", "10 % 3 + 2 * 5", "=", 10 % 3 + 2 * 5)
print("Ejercicio 10:", "(8 + 2) * 3 ** 2", "=", (8 + 2) * 3 ** 2)
print("Ejercicio 11:", "7 + 2 * (3 + 5) / 4", "=", 7 + 2 * (3 + 5) / 4)
print("Ejercicio 12:", "2 ** 3 * 4 / 2", "=", 2 ** 3 * 4 / 2)
print("Ejercicio 13:", "9 - 6 + 3 ** 2", "=", 9 - 6 + 3 ** 2)
print("Ejercicio 14:", "(7 - 2) * 5 + 3 ** 2", "=", (7 - 2) * 5 + 3 ** 2)
print("Ejercicio 15:", "4 * 2 ** 3 / 8 + 1", "=", 4 * 2 ** 3 / 8 + 1)


print("\n=== Extra: operadores explorados en la Sección 3 ===")

# Exponenciación: entero vs flotante según el tipo de los operandos
print(2 ** 3, 2 ** 3., 2. ** 3, 2. ** 3.)

# Multiplicación
print(2 * 3, 2 * 3., 2. * 3, 2. * 3.)

# División (siempre da flotante)
print(6 / 3, 6 / 3., 6. / 3, 6. / 3.)

# División entera (//): trunca hacia el entero inferior más cercano
print(6 // 4, 6. // 4)
print(-6 // 4, 6. // -4)

# Módulo (%)
print(14 % 4)   # 2
print(12 % 4.5)

# Enlazado de operadores: izquierda a derecha (excepto **)
print(9 % 6 % 2)      # (9 % 6) % 2 = 1
print(2 ** 2 ** 3)     # 2 ** (2 ** 3) = 256 -> ** enlaza a la derecha

# Operadores unarios y precedencia con **
print(-3 ** 2)   # -(3 ** 2) = -9, no (-3) ** 2
print(-2 ** 3)   # -(2 ** 3) = -8

# Expresión con múltiples paréntesis
print((5 * ((25 % 13) + 100) / (2 * 13)) // 2)

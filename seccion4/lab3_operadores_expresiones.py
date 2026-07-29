# Sección 4 - LAB: Operadores y expresiones
#
# Enunciado del laboratorio:
# Leer un valor float en una variable x, y evaluar la expresión:
#   3x^3 - 2x^2 + 3x - 1
# El resultado se debe asignar a la variable y (el operador de
# multiplicación se debe escribir explícitamente).
#
# Datos de prueba y salida esperada:
#   x = 0   -> y = -1.0
#   x = 1   -> y = 3.0
#   x = -1  -> y = -9.0

# Se prueban los tres valores solicitados en el enunciado, uno a la vez:
valores_de_prueba = [0, 1, -1]

for x in valores_de_prueba:
    x = float(x)  # nos aseguramos de que x sea de tipo float
    y = 3 * x ** 3 - 2 * x ** 2 + 3 * x - 1
    print("y =", y)


# ------------------------------------------------------------------
# Uso de un solo valor de prueba a la vez (como en el editor original)
# ------------------------------------------------------------------
x = -1  # Aquí se puede cambiar el dato de prueba
x = float(x)
y = 3 * x ** 3 - 2 * x ** 2 + 3 * x - 1
print("y =", y)

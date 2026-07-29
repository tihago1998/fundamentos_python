# Sección 1 - LAB: Dando formato a la salida
#
# Enunciado del laboratorio:
# Partiendo del dibujo de una flecha hecho con varias invocaciones de
# print(), se pide experimentar:
#   1) minimizar el número de invocaciones de print() insertando "\n"
#      dentro de las cadenas;
#   2) hacer la flecha del doble de tamaño, manteniendo las proporciones;
#   3) duplicar la flecha, colocando ambas una al lado de la otra,
#      usando el truco de multiplicar una cadena: "string" * 2;
#   4) (para experimentar manualmente en el editor): quitar comillas,
#      quitar paréntesis, cambiar print por Print, cambiar comillas por
#      apóstrofes, y observar los errores/resultados.

# --- Versión original (una invocación de print() por línea) ---
print("    *")
print("   * *")
print("  *   *")
print(" *     *")
print("***   ***")
print("  *   *")
print("  *   *")
print("  *****")

print()  # línea en blanco para separar los resultados

# --- 1) La misma flecha, minimizando las invocaciones con \n ---
print("    *\n"
      "   * *\n"
      "  *   *\n"
      " *     *\n"
      "***   ***\n"
      "  *   *\n"
      "  *   *\n"
      "  *****")

print()

# --- 2) La flecha al doble de tamaño, manteniendo las proporciones ---
# Truco: cada carácter (incluidos los espacios) se duplica horizontalmente,
# y cada línea se imprime dos veces para duplicar también en vertical.
flecha = [
    "    *",
    "   * *",
    "  *   *",
    " *     *",
    "***   ***",
    "  *   *",
    "  *   *",
    "  *****",
]

for linea in flecha:
    linea_doble = "".join(caracter * 2 for caracter in linea)
    print(linea_doble)
    print(linea_doble)

print()

# --- 3) Dos flechas una al lado de la otra, usando "string" * 2 ---
for linea in flecha:
    print(linea * 2)

# Sección 1 - LAB: Trabajando con la función print()
#
# Enunciado del laboratorio:
# 1) Usar print() para imprimir "¡Hola, Mundo!" con comillas dobles.
# 2) Usar print() de nuevo para imprimir el nombre del aprendiz.
# 3) Quitar las comillas dobles y observar el error que arroja Python.
# 4) Quitar los paréntesis (con las comillas puestas de nuevo) y observar
#    el error que arroja Python.
# 5) Experimentar: comillas simples, varios print() en la misma línea /
#    en líneas distintas.

# --- Paso 1 y 2: versión correcta y funcional ---
print("¡Hola, Mundo!")
print("Santiago Varela Peña")

# --- Paso 3: ¿qué pasa si quitamos las comillas? ---
# Código que se probó (comentado porque NO es válido, solo es el experimento):
#   print(¡Hola, Mundo!)
# Resultado: Python lanza un SyntaxError. Sin las comillas, Python ya no
# interpreta el contenido como una cadena de texto (datos), sino que intenta
# leerlo como código/nombres, y el símbolo "¡" y la coma dentro del
# paréntesis no forman una expresión válida -> "SyntaxError: invalid syntax".

# --- Paso 4: ¿qué pasa si quitamos los paréntesis (con las comillas puestas)? ---
# Código que se probó (comentado porque NO es válido, solo es el experimento):
#   print "¡Hola, Mundo!"
# Resultado: en Python 3 esto lanza un SyntaxError:
# "Missing parentheses in call to 'print'. Did you mean print(...)?"
# Esto pasaba en Python 2 (donde print era una instrucción/statement), pero
# en Python 3 print es una función y SIEMPRE requiere paréntesis.

# --- Paso 5: experimentando con comillas simples y múltiples print() ---
print('¡Hola, Mundo!')          # comillas simples: funciona exactamente igual
print("Santiago", "Varela", "Peña")  # múltiples argumentos en una sola línea

print("Primera línea de un print"); print("Segunda instrucción, misma línea física")
# Nota: el punto y coma (;) permite poner más de una instrucción en la misma
# línea física, aunque no es una práctica recomendada ni muy usada en Python.

print("Ahora cada print() está")
print("en su propia línea,")
print("que es la forma más común y legible de escribir el código.")

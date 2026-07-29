# Sección 2 - LAB: Literales de Python - Cadenas
#
# Enunciado del laboratorio:
# Escribir un fragmento de código DE UNA SOLA LÍNEA, utilizando la función
# print(), así como los caracteres de nuevalínea (\n) y de escape (\"),
# para que coincida con la salida esperada (las comillas también son
# parte de la salida):
#
# Salida esperada:
#   "Estoy"
#   ""aprendiendo""
#   """Python"""

print("\"Estoy\"\n\"\"aprendiendo\"\"\n\"\"\"Python\"\"\"")


# ------------------------------------------------------------------
# Extra: práctica adicional sobre literales de Python vistos en la sección
# ------------------------------------------------------------------

# Literales enteros: decimal, octal y hexadecimal
print(123)          # entero decimal
print(0o123)        # entero octal -> equivale a 83 en decimal
print(0x123)        # entero hexadecimal -> equivale a 291 en decimal
print(11_111_111)   # guion bajo como separador de miles (solo legibilidad)

# Literales flotantes, incluida la notación científica
print(2.5)
print(-0.4)
print(3E8)          # notación científica: 3 * 10**8
print(6.62607E-34)  # Constante de Planck, en notación científica

# Enteros vs flotantes: 4 y 4.0 no son del mismo tipo
print(4, type(4))
print(4.0, type(4.0))

# Cadenas: dos formas de incluir comillas dentro de una cadena
print("Me gusta \"Monty Python\"")   # usando el carácter de escape
print('Me gusta "Monty Python"')     # usando comillas simples para delimitar
print('I\'m Monty Python.')          # apóstrofe escapado dentro de comillas simples

# Valores booleanos
print(True > False)   # True  (1 > 0)
print(True < False)   # False (1 < 0)

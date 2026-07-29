# Sección 4 - LAB: Variables - Un convertidor simple
#
# Enunciado del laboratorio:
# 1 milla equivale aproximadamente a 1.61 kilómetros.
# Completar el programa para convertir de millas a kilómetros y de
# kilómetros a millas, usando los datos ya provistos en el código
# (sin modificar las líneas existentes).
#
# Salida esperada:
#   7.38 millas son 11.88 kilómetros
#   12.25 kilómetros son 7.61 millas

kilometers = 12.25
miles = 7.38
miles_to_kilometers = miles * 1.61
kilometers_to_miles = kilometers / 1.61
print(miles, "millas son", round(miles_to_kilometers, 2), "kilómetros")
print(kilometers, "kilómetros son", round(kilometers_to_miles, 2), "millas")


# ------------------------------------------------------------------
# Experimentar: otros convertidores (USD a EUR, temperatura, etc.)
# ------------------------------------------------------------------
usd = 100.0
tasa_usd_a_eur = 0.92
eur = usd * tasa_usd_a_eur
print(usd, "USD son", round(eur, 2), "EUR")

celsius = 28.0
fahrenheit = celsius * 9 / 5 + 32
print(celsius, "°C son", round(fahrenheit, 1), "°F")

# Redondeando a distinto número de decimales, y sin especificar ninguno
pi_aprox = 22 / 7
print(round(pi_aprox, 1))   # 1 decimal
print(round(pi_aprox, 3))   # 3 decimales
print(round(pi_aprox))      # sin decimales -> regresa un entero

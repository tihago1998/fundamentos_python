# Fundamentos de Python - Variables, Operadores y Manipulación de Cadenas

Proyecto realizado por **Santiago Varela Peña** para la actividad
`GA1-220501093-04-AA1-EV01` del programa **Tecnología en Análisis y
Desarrollo de Software (ADSO)** - Ficha 3223873, SENA.
Instructor: Efrén Moreno Valoyes.

## Estructura del repositorio

```
fundamentos_python/
├── seccion1/
│   ├── lab1_print_basico.py
│   ├── lab2_print_argumentos.py
│   └── lab3_formato_salida.py
├── seccion2/
│   └── lab_literales_cadenas.py
├── seccion3/
│   ├── operadores_matematicos.py
│   └── operadores.md
├── seccion4/
│   ├── lab1_variables.py
│   ├── lab2_convertidor_simple.py
│   └── lab3_operadores_expresiones.py
└── README.md
```

## Contenido por sección

- **Sección 1 - ¡Hola, Mundo!**: uso de la función `print()`, sus
  argumentos (`sep`, `end`) y formato de salida con f-strings y `.format()`.
- **Sección 2 - Literales de Python**: literales de cadena (comillas
  simples, dobles, triples, raw strings), concatenación, slicing y
  métodos básicos de string.
- **Sección 3 - Operadores**: ejercicios de operadores matemáticos,
  documentados a detalle más abajo.
- **Sección 4 - Variables**: creación de variables (historia de las
  manzanas de Juan, María y Adán), un convertidor de millas a
  kilómetros y viceversa, y la evaluación de la expresión algebraica
  `3x³ - 2x² + 3x - 1` usando operadores.

## Ejercicios de Operadores Matemáticos (Sección 3)

Documentación completa: [`seccion3/operadores.md`](seccion3/operadores.md)
Comprobación en Python: [`seccion3/operadores_matematicos.py`](seccion3/operadores_matematicos.py)

### Lógica utilizada

Se resolvieron 15 expresiones aritméticas de forma manual, aplicando la
jerarquía de prioridades de Python:

1. Paréntesis `()` primero.
2. Exponenciación `**` (con enlazado hacia la derecha).
3. Multiplicación `*`, división `/`, división entera `//` y módulo `%`
   (con enlazado hacia la izquierda, misma prioridad entre ellos).
4. Suma `+` y resta `-` al final (también con enlazado hacia la izquierda).

Cada ejercicio en `operadores.md` muestra el paso a paso de la
resolución (qué operación se resuelve primero y por qué), y
`operadores_matematicos.py` verifica cada resultado con Python.

### Ejemplo de salida (Ejercicio 1)

```
Ejercicio 1: 5 + 3 * 2 = 11
```

La multiplicación (`3 * 2 = 6`) tiene mayor prioridad que la suma, así
que se resuelve primero y luego se suma `5 + 6 = 11`.

Para ver el detalle de los 15 ejercicios, consulta
[`seccion3/operadores.md`](seccion3/operadores.md).

## Cómo ejecutar los scripts

Cada script se puede ejecutar de forma independiente con Python 3, por ejemplo:

```bash
python seccion3/operadores_matematicos.py
```

## Autor

Santiago Varela Peña - Aprendiz ADSO, Ficha 3223873, SENA.

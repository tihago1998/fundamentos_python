# Ejercicios de Operadores Matemáticos

Solución manual de cada ejercicio, siguiendo la jerarquía de prioridades de
Python (paréntesis → exponenciación → multiplicación/división/módulo →
suma/resta), y comprobación posterior con el script
[`operadores_matematicos.py`](operadores_matematicos.py).

## Ejercicio 1

Expresión: `5 + 3 * 2`

**Paso a paso:**
1. Identificar las operaciones y su prioridad: suma (`+`) y multiplicación (`*`).
   La multiplicación tiene mayor prioridad que la suma.
2. Realizar la multiplicación primero: `3 * 2 = 6`
3. Realizar la suma: `5 + 6 = 11`

**Resultado final:** `11`

## Ejercicio 2

Expresión: `8 / 2 + 4 * 3`

**Paso a paso:**
1. `/` y `*` tienen la misma prioridad (mayor que la suma), se resuelven de
   izquierda a derecha, cada una en su propio término.
2. `8 / 2 = 4.0` (la división `/` en Python siempre da como resultado un flotante)
3. `4 * 3 = 12`
4. Sumar ambos resultados: `4.0 + 12 = 16.0`

**Resultado final:** `16.0`

## Ejercicio 3

Expresión: `(7 + 3) * 2 - 5`

**Paso a paso:**
1. Resolver primero el paréntesis: `7 + 3 = 10`
2. Multiplicar: `10 * 2 = 20`
3. Restar: `20 - 5 = 15`

**Resultado final:** `15`

## Ejercicio 4

Expresión: `10 - 4 + 2 * 3`

**Paso a paso:**
1. La multiplicación tiene mayor prioridad: `2 * 3 = 6`
2. Resta y suma tienen la misma prioridad, se resuelven de izquierda a derecha:
   `10 - 4 = 6`
3. `6 + 6 = 12`

**Resultado final:** `12`

## Ejercicio 5

Expresión: `(10 / 2) * (3 + 2) - 4`

**Paso a paso:**
1. Resolver los paréntesis: `10 / 2 = 5.0` y `3 + 2 = 5`
2. Multiplicar: `5.0 * 5 = 25.0`
3. Restar: `25.0 - 4 = 21.0`

**Resultado final:** `21.0`

## Ejercicio 6

Expresión: `2 + 3 * (4 - 1)`

**Paso a paso:**
1. Resolver el paréntesis: `4 - 1 = 3`
2. Multiplicar: `3 * 3 = 9`
3. Sumar: `2 + 9 = 11`

**Resultado final:** `11`

## Ejercicio 7

Expresión: `5 * 2 ** 3`

**Paso a paso:**
1. La exponenciación tiene la prioridad más alta: `2 ** 3 = 8`
2. Multiplicar: `5 * 8 = 40`

**Resultado final:** `40`

## Ejercicio 8

Expresión: `6 + 4 / 2 ** 2`

**Paso a paso:**
1. Exponenciación primero: `2 ** 2 = 4`
2. División: `4 / 4 = 1.0`
3. Suma: `6 + 1.0 = 7.0`

**Resultado final:** `7.0`

## Ejercicio 9

Expresión: `10 % 3 + 2 * 5`

**Paso a paso:**
1. Módulo y multiplicación tienen mayor prioridad que la suma, cada una en su
   propio término: `10 % 3 = 1` (residuo de dividir 10 entre 3) y `2 * 5 = 10`
2. Sumar: `1 + 10 = 11`

**Resultado final:** `11`

## Ejercicio 10

Expresión: `(8 + 2) * 3 ** 2`

**Paso a paso:**
1. Paréntesis: `8 + 2 = 10`
2. Exponenciación: `3 ** 2 = 9`
3. Multiplicar: `10 * 9 = 90`

**Resultado final:** `90`

## Ejercicio 11

Expresión: `7 + 2 * (3 + 5) / 4`

**Paso a paso:**
1. Paréntesis: `3 + 5 = 8`
2. `*` y `/` tienen la misma prioridad, de izquierda a derecha: `2 * 8 = 16`,
   luego `16 / 4 = 4.0`
3. Sumar: `7 + 4.0 = 11.0`

**Resultado final:** `11.0`

## Ejercicio 12

Expresión: `2 ** 3 * 4 / 2`

**Paso a paso:**
1. Exponenciación primero: `2 ** 3 = 8`
2. `*` y `/` de izquierda a derecha: `8 * 4 = 32`, luego `32 / 2 = 16.0`

**Resultado final:** `16.0`

## Ejercicio 13

Expresión: `9 - 6 + 3 ** 2`

**Paso a paso:**
1. Exponenciación primero: `3 ** 2 = 9`
2. Resta y suma de izquierda a derecha: `9 - 6 = 3`, luego `3 + 9 = 12`

**Resultado final:** `12`

## Ejercicio 14

Expresión: `(7 - 2) * 5 + 3 ** 2`

**Paso a paso:**
1. Paréntesis: `7 - 2 = 5`
2. Exponenciación: `3 ** 2 = 9`
3. Multiplicación: `5 * 5 = 25`
4. Suma: `25 + 9 = 34`

**Resultado final:** `34`

## Ejercicio 15

Expresión: `4 * 2 ** 3 / 8 + 1`

**Paso a paso:**
1. Exponenciación primero: `2 ** 3 = 8`
2. `*` y `/` de izquierda a derecha: `4 * 8 = 32`, luego `32 / 8 = 4.0`
3. Suma: `4.0 + 1 = 5.0`

**Resultado final:** `5.0`

## Resumen de resultados

| Ejercicio | Expresión | Resultado |
|---|---|---|
| 1 | `5 + 3 * 2` | `11` |
| 2 | `8 / 2 + 4 * 3` | `16.0` |
| 3 | `(7 + 3) * 2 - 5` | `15` |
| 4 | `10 - 4 + 2 * 3` | `12` |
| 5 | `(10 / 2) * (3 + 2) - 4` | `21.0` |
| 6 | `2 + 3 * (4 - 1)` | `11` |
| 7 | `5 * 2 ** 3` | `40` |
| 8 | `6 + 4 / 2 ** 2` | `7.0` |
| 9 | `10 % 3 + 2 * 5` | `11` |
| 10 | `(8 + 2) * 3 ** 2` | `90` |
| 11 | `7 + 2 * (3 + 5) / 4` | `11.0` |
| 12 | `2 ** 3 * 4 / 2` | `16.0` |
| 13 | `9 - 6 + 3 ** 2` | `12` |
| 14 | `(7 - 2) * 5 + 3 ** 2` | `34` |
| 15 | `4 * 2 ** 3 / 8 + 1` | `5.0` |

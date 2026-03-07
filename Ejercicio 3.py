"""
GRUPO C - Ejercicio 3

Instrucciones:
  a) Identifique el error de sintaxis y explique cómo corregirlo.
  b) Indique si el paradigma es Imperativo o Declarativo y justifique su respuesta.
     ¿En qué se diferencia este estilo del código del Ejercicio 2?
"""

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

pares_al_cuadrado = [x ** 2 for x in numeros if x % 2 == 0]

print(pares_al_cuadrado)


"Corrección: El error de sintaxis está en la condición del filtro, donde se usa un solo signo igual (=) en lugar de dos (==) para "
"comparar si el número es par. La línea corregida sería:"

"Es un paradigma Declarativo, ya que se describe lo que se quiere obtener (los números pares al cuadrado) sin especificar los pasos detallados para lograrlo. "

"Se Diferencia con el codigo anterior del Ejercicio 2, ya que en el Ejercicio 2 se sigue un estilo más Imperativo, donde se definen clases y métodos para manipular datos de manera explícita,"
" mientras que en este ejercicio se utiliza una comprensión de listas para generar el resultado de manera más concisa y declarativa."
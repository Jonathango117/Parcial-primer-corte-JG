"""
GRUPO C - Ejercicio 2

Instrucciones:
  a) Identifique el error. ¿Cómo se debería acceder correctamente al salario?
  b) Indique si el paradigma es Imperativo o Declarativo y justifique su respuesta.
     ¿Qué principio de la POO se está violando?
"""

class Empleado:
    def __init__(self, nombre: str, salario: float):
        self.nombre = nombre
        self.__salario = salario

    def get_salario(self):
        return self.__salario

    def aumentar_salario(self, porcentaje: float):
        self.__salario *= (1 + porcentaje)


emp = Empleado("Laura", 3000)
emp.aumentar_salario(0.10)
print(f"Salario: {emp.__salario}")   # <- revisar esta línea


# CORRECCIÓN: Usar el getter público
print(f"Salario: {emp.get_salario()}")   # Imprime: Salario: 3300.0


"El error es que se intentó acceder directamente al atributo privado __salario, lo cual no es permitido en Python."
"Para acceder correctamente al salario, se debe usar el método público get_salario() que devuelve el valor del salario."

"Al poner __En Python, cuando pones dos guiones bajos al inicio de un atributo (__salario), se activa un mecanismo llamado "
"Name Mangling ofuscación de nombre"

"Y es Inperactiva debido a que se deben seguir pasos específicos para acceder a los datos por ejemplo asignar un salario previo para hacer"
"el aumento y luego acceder a el por medio del metodo get_salario() para obtener el resultado final"
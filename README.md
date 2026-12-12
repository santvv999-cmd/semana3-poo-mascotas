Taller Práctico Semana 3: Programación Tradicional vs. Programación Orientada a Objetos

Estudiante: VELASCO VILLARREAL SANTIAGO DAVID
Asignatura: Programación Orientada a Objetos

Descripción de los programas desarrollados

En este repositorio se implementa un sistema básico de registro de mascotas en Python utilizando dos enfoques distintos para resolver el mismo problema (registrar nombre, especie y edad, y mostrar la información):

Programación Tradicional (programacion_tradicional/tradicional.py):
Resuelve el problema mediante variables y funciones independientes que solicitan los datos por teclado y muestran la información organizada en consola, sin utilizar clases ni objetos.

Programación Orientada a Objetos (programacion_poo/mascota.py y programacion_poo/main.py):
Organiza la solución mediante la clase Mascota (con los atributos nombre, especie y edad, y los métodos mostrar_informacion() y hacer_sonido()), separando la definición de la clase (mascota.py) de la creación y ejecución de dos objetos (main.py).

Estructura del proyecto
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md

Reflexión: Diferencias entre Programación Tradicional y POO
Organización del código: En la programación tradicional el programa gira en torno a funciones y variables sueltas que reciben datos como parámetros; en POO el código se organiza en clases y módulos reutilizables (mascota.py y main.py).
Manejo de la información: En el enfoque tradicional, si se quieren manejar varias mascotas hay que guardar los datos en tuplas o listas por separado; en POO cada mascota es un objeto independiente que agrupa sus propios atributos y comportamientos (mascota1, mascota2).
Escalabilidad y mantenimiento: La POO facilita ampliar el programa (por ejemplo, agregar nuevos métodos o crear más mascotas sin repetir lógica), mientras que el enfoque tradicional es práctico para programas pequeños y secuenciales.

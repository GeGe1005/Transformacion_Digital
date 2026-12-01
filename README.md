# Transformacion_Digital
CULTURA DIGITAL Y SOCIEDAD : Evaluación Primer Parcial

# Transformacion_Digital

Repositorio académico del curso **Cultura Digital y Sociedad**, correspondiente a la Unidad 1: **La era digital y su impacto en la Ciencia de Datos**.

## Descripción

Este repositorio contiene un ejemplo práctico de buenas prácticas de programación en Python, control de versiones con Git y documentación mediante `README.md` y docstrings. El objetivo es evidenciar cómo la Transformación Digital se relaciona con la Ciencia de Datos y cómo se aplican prácticas profesionales en un proyecto colaborativo.

## Importancia de la Transformación Digital en Ciencia de Datos

La Transformación Digital no consiste únicamente en digitalizar procesos, sino en **reinventar modelos de negocio, servicios y estrategias organizacionales** mediante tecnologías como la Inteligencia Artificial, el Big Data y la computación en la nube.

En la Ciencia de Datos, esta transformación es fundamental porque:

- Genera grandes volúmenes de datos que deben ser almacenados, procesados y analizados.
- Permite pasar de decisiones basadas en intuición a decisiones basadas en evidencia.
- Impulsa nuevos modelos de negocio y servicios personalizados.
- Exige profesionales capaces de programar, controlar versiones, documentar y actuar con ética.
- Plantea desafíos de privacidad, seguridad, sesgo algorítmico y equidad social.

Por ello, un científico de datos no solo debe dominar herramientas técnicas, sino también comprender el impacto social y ético de sus análisis.

## Contenido del repositorio

```text
Transformacion_Digital/
│
├── README.md          # Descripción e importancia del proyecto
└── promedio.py        # Script con función documentada para calcular el promedio

Requisitos
Python 3.8 o superior

No se requieren librerías externas para ejecutar promedio.py

Uso
Ejecutar el script desde la terminal:

bash
python promedio.py
El script calcula el promedio de una lista de números y valida que la lista no esté vacía y que todos los elementos sean numéricos.

## Contenido del repositorio
text```
Ejemplo de función incluida
python
def calcular_promedio(numeros):
    """
    Calcula el promedio aritmético de una lista de números.

    Parámetros
    ----------
    numeros : list[float] | list[int]
        Lista de valores numéricos. Debe contener al menos un elemento.

    Retorna
    -------
    float
        El promedio de los números de la lista.

    Excepciones
    -----------
    ValueError
        Si la lista está vacía.
    TypeError
        Si algún elemento no es numérico.

    Ejemplo
    -------
    >>> calcular_promedio([10, 20, 30])
    20.0
    """
    if not numeros:
        raise ValueError("La lista no puede estar vacía.")
    if not all(isinstance(n, (int, float)) for n in numeros):
        raise TypeError("Todos los elementos deben ser numéricos.")
    return sum(numeros) / len(numeros)

Buenas prácticas aplicadas

Código modular y con una única responsabilidad.
Función documentada con docstrings.
Validación de errores mediante excepciones claras.
Uso de control de versiones con Git y GitHub.
Repositorio organizado y con documentación inicial.

Consideraciones éticas

El uso de datos y algoritmos debe considerar:
Equidad: evitar que los modelos reproduzcan sesgos históricos.
Transparencia: permitir auditar y explicar las decisiones algorítmicas.
Privacidad: proteger los datos personales y cumplir regulaciones.
Responsabilidad: asumir las consecuencias sociales del uso de la tecnología.

Autor
ESTEFANIA GISSELLA GRIJALVA ENRIQUEZ



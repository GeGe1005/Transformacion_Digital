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
    >>> calcular_promedio([1.5, 2.5])
    2.0
    """
    if not numeros:
        raise ValueError("La lista no puede estar vacía.")
    if not all(isinstance(n, (int, float)) for n in numeros):
        raise TypeError("Todos los elementos deben ser numéricos.")
    return sum(numeros) / len(numeros)
if __name__ == "__main__":
    # Pruebas rápidas
    print(calcular_promedio([10, 20, 30]))     # 20.0
    print(calcular_promedio([1.5, 2.5, 3.5]))  # 2.5
    print(calcular_promedio([5]))              # 5.0

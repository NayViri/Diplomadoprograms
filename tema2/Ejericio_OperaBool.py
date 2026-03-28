def Comparacion_longitud(palabra1,palabra2):
    longitud1 = len(palabra1)
    longitud2 = len(palabra2)
    comparar = longitud1 == longitud2
    return comparar

palabra1 = "Gato"
palabra2 = "Perro"
medidalong = Comparacion_longitud(palabra1,palabra2)
print(f"¿Son {palabra1} y {palabra2} dos palabras con la misma longitud? {medidalong}")



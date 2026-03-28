def contar_caracteres(frase):
    longitud = len(frase)
    print(f"La frase '{frase}'tiene{longitud} caracteres.")

#llamada funcion
contar_caracteres("Aprender Python es divertido")

#funcion convertir y mostrar tipos
def convertir_numero(numero):
    cadena = str(numero)
    flotante = float(numero)
    print(f"Entero: {numero}, Tipo: {type(numero)}")
    print(f"Cadena: {cadena}, Tipo: {type(cadena)}")
    print(f"Flotante: {flotante}, Tipo: {type(flotante)}")

convertir_numero(42)

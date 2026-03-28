palabra_adivinar = "Escalera"

def adivinar_palabra (letra_prueba,palabra_intento):
    letra_en_palabra = letra_prueba in palabra_intento 
    return letra_en_palabra
   

letra_prueba = "a"
palabra_intento = "Escuela"
# llamar función
letra_en_palabra = adivinar_palabra(letra_prueba,palabra_intento)
   
print(f"¿La letra de prueba se encuentra en la palabra?{letra_en_palabra}")

letra_prueba_t = len(palabra_intento)
palabra_intento_t = len(palabra_adivinar)
text = palabra_intento == palabra_adivinar


print(f"El jugador gana:{text}")
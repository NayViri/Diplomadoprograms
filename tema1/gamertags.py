def cabecera():
    """ Muestra la cabecera de la aplicación"""
    titulo= r"""  _____                         _____               
|  __ \                       |_   _|              
| |  \/ __ _ _ __ ___   ___ _ __| | __ _  __ _ ___ 
| | __ / _` | '_ ` _ \ / _ \ '__| |/ _` |/ _` / __|
| |_\ \ (_| | | | | | |  __/ |  | | (_| | (_| \__ \
 \____/\__,_|_| |_| |_|\___|_|  \_/\__,_|\__, |___/
                                          __/ |    
                                         |___/     
        🎮 ¡Crea tu identidad gamer! 🎮
      """
    
    print(titulo)

#cabecera()

def crear_tag_básico(nombre):
    """Crea un gamertag básico usando las primeras 4 letras del nombre,
    
    Parámetro:
    nombre(str): El nombre del usuario
    
    Retotna:
    str: Gamertag básico
    """
    tag = nombre[0:4]
    return tag

#tag_básico = crear_tag_básico("Viridiana")
#print(tag_básico)

def crear_tag_invertido(nombre):
    """
    Crea un gamertag invirtiendo el nombre completo

    Parámetro:
    nombre(str): El nombre del usuario

    Retorna:
    str: Gamertag (nombre) invertido
    """
    tag = nombre[::-1]
    return tag
#tag_invertido = crear_tag_invertido("Viridiana")
#print(tag_invertido)

def crear_tag_intercalado(nombre, apellido):
    """
    Crea un gamertag combinando letras del nombre y apellido. 

        Ejemplo: nombre="Juan", apellido="Perez" → "JPuanerez" 

    Parámetros: 
    nombre (str): El nombre del usuario 
    apellido (str): El apellido del usuario 

    Retorna: 
    None (imprime directamente) 
    """
    inicio_nombre = nombre[0]
    inicio_apellido = apellido[0]
    resto_nombre = nombre [1:]
    resto_apellido = apellido[1:]
    
    print("3. TAG INTERCALADO:", inicio_nombre, inicio_apellido, resto_nombre, resto_apellido, sep="")
    

def crear_tag_elite(nombre): 

        """ 
        Crea un gamertag "elite" usando inicio y final del nombre. 

        Ejemplo: "Santiago" → "Sago" 

        Parámetro: 
        nombre (str): El nombre del usuario 

        Retorna: 
        None (imprime directamente) 
        """ 
        inicio= nombre[:2]
        final= nombre[-2:]
    

        print("4. TAG ELITE:", inicio, final, sep="")
#pass 

def crear_tag_con_numero(nombre, numero_favorito): 

        """ 

        Crea un gamertag añadiendo número al final. 

        Parámetros: 
        nombre (str): El nombre del usuario 
        numero_favorito (int): Número favorito del usuario 

        Retorna: 
        None (imprime directamente) 

        """ 
        print("5. TAG CON NÚMERO:", nombre[:5], numero_favorito, sep="")
#pass

def mostrar_estadisticas(nombre): 

        """ 

        Muestra estadísticas del nombre proporcionado. 
        
        Parámetro: 
        nombre (str): El nombre a analizar 

        Retorna: 
        None (imprime directamente) 

        """ 
        longitud_nombre = len(nombre)
        print("\nEstadisticas de tu nombre:")
        print("Nombre completo", nombre)
        print("Longitud del nombre:", longitud_nombre)
        print("Primera letra:", nombre[0])
        print("Última letra:", nombre[-1])


def generar_todas_opciones(nombre, apellido, numero):
      """
      Genera y muestra todas las opciones de gamertags 

      Parámetros:
      nombre(str): Nombre del usuario
      apellido(str): Apellido del usuario
      número (str): Número favorito del usuario

      Retorna:
      None (Imprimir directamente)
      """
      print("\n==========================")
      print("TUS OPCIONES DE GAMERTAG:")
      print("============================")

      tag_básico = crear_tag_básico(nombre)
      print("\n1. TAG BÁSICO:", tag_básico)
      print("2. TAG INVERTIDO:", crear_tag_invertido(nombre))
      crear_tag_intercalado(nombre, apellido)
      crear_tag_elite(nombre)
      crear_tag_con_numero(nombre, numero)

      print("\n==============================================")

    



# ==================================================
# APLICACIÓN PRINCIPAL
# ==================================================
# Llamar la funcion cabecera

cabecera()
    
    # Solicitar datos al usuario
nombre = input("\n Introduce tu nombre: ")
apellido = input("Introduce tu apellido: ")
numero = input(" Introduce tu número favorito: ")

#Mostrar estadisticas del nombre
mostrar_estadisticas(nombre)
generar_todas_opciones(nombre, apellido, numero)

print("\n ¡Elige tu favorito y conquista el mundo gamer!\n")

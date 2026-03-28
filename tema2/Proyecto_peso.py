    # ========================================== 

    # CALCULADORA DE SALUD

    # ========================================== 

def calcular_imc(peso_kg, altura_m):
    return peso_kg / (altura_m ** 2)


def es_peso_saludable(imc):
    return imc >= 18.5 and imc <= 24.9


def tiene_sobrepeso(imc):
    return imc >= 25


def tiene_bajo_peso(imc):
    return imc < 18.5


def calcular_calorias_diarias(peso_kg, altura_cm, edad, es_hombre):
    calorias_hombre = 88.362 + (13.397 * peso_kg) + (4.799 * altura_cm) - (5.677 * edad)
    calorias_mujer = 447.593 + (9.247 * peso_kg) + (3.098 * altura_cm) - (4.330 * edad)

    return es_hombre * calorias_hombre + (1 - es_hombre) * calorias_mujer


def calcular_agua_diaria(peso_kg):
    return (peso_kg * 35) / 1000


def calcular_ritmo_cardiaco_maximo(edad):
    return 220 - edad


# ==========================================
# MENÚ INTERACTIVO
# ==========================================

while True:
    print("\n===== CALCULADORA DE SALUD =====")
    print("1. Calcular IMC")
    print("2. Ver estado de peso")
    print("3. Calcular calorías diarias")
    print("4. Calcular agua diaria")
    print("5. Calcular ritmo cardiaco máximo")
    print("6. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        peso = float(input("Ingresa tu peso (kg): "))
        altura = float(input("Ingresa tu altura (m): "))
        imc = calcular_imc(peso, altura)
        print("Tu IMC es:", imc)

    elif opcion == "2":
        imc = float(input("Ingresa tu IMC: "))
        print("Peso saludable:", es_peso_saludable(imc))
        print("Sobrepeso:", tiene_sobrepeso(imc))
        print("Bajo peso:", tiene_bajo_peso(imc))

    elif opcion == "3":
        peso = float(input("Peso (kg): "))
        altura = float(input("Altura (cm): "))
        edad = int(input("Edad: "))
        sexo = input("¿Eres hombre? (si/no): ")

        es_hombre = sexo == "si"

        calorias = calcular_calorias_diarias(peso, altura, edad, es_hombre)
        print("Calorías diarias:", calorias)

    elif opcion == "4":
        peso = float(input("Peso (kg): "))
        agua = calcular_agua_diaria(peso)
        print("Debes tomar:", agua, "litros de agua al día")

    elif opcion == "5":
        edad = int(input("Edad: "))
        ritmo = calcular_ritmo_cardiaco_maximo(edad)
        print("Ritmo cardiaco máximo:", ritmo, "ppm")


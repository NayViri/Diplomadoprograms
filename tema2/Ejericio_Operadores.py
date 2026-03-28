print("Calculadora de calorias")
 
def calculadora_calorias(num1, num2, num3):
    carbohidratos = num1 * 4
    proteinas = num2 * 4
    grasas = num3 * 9
    return carbohidratos+proteinas+grasas

total_calorias= calculadora_calorias(10,40,5)
print(f"El resultado de las calorias es:{total_calorias}")


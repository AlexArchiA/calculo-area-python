 # Paso 1: Solicitar al usuario ingrese el radio del circulo. 

import math


radio = float(input("Por favor, ingrese el radio del circulo: "))

# Paso 2: Calcular el area del circulo utilizando ela formula area = π * radio^2

area = math.pi * (radio ** 2)

# Paso 3: Mostras al usuario el area calculada

print("El área del circulo con radio", radio, "es: ", area)

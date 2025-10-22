import math

#Paso 1 : solicitar al usuario que ingrese el radio del  círculo.

radio = float (input("por favor, ingrese el radio del círculo: "))

#Paso 2 :calcular el área del círculo utilizando la fórmula area =  pi * radio^2

area = math.pi * ( radio**2)

#Pao 3 : mostrar al usuario el área calculada 

print("El área del circulo con radio", radio, "es: ", area )
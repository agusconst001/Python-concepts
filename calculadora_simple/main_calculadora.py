from operaciones_matematicas import *

numeroA = int(input("Ingrese un número entero: "))
operador = input("Ingrese un operador (+, -, *, / o =): ")
continuar = True

guardador = numeroA

while continuar: ## continua hasta el continuar sea False
    if operador == "=":
        continuar = False
        print("Cálculo finalizado.")
        print("El resultado final es:", guardador)
    else:
        numeroB = int(input("Ingrese otro número entero: "))
        resultado= calculo(guardador, numeroB, operador)
        guardador = resultado
        operador = input("Ingrese un operador (+, -, *, / o =): ")
        
print(resultado)
        
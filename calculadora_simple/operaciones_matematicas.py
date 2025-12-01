"""MODULO FUNCIONES MATEMATICAS BASICAS"""

def sumar(a, b):
    resultado_suma = a + b
    return resultado_suma

def restar(a, b):
    resultado_resta = a - b
    return resultado_resta

def multiplicar(a, b):
    resultado_multiplicacion = a * b
    return resultado_multiplicacion

def dividir(a, b):
    if b == 0:
        return False
    resultado_division = a / b
    return resultado_division


def calculo(a, b, operador):
    if operador == "+":
        return sumar(a, b)
    elif operador == "-":
        return restar(a, b)
    elif operador == "*":
        return multiplicar(a, b)
    elif operador == "/":
        return dividir(a, b)
    else:
        return None
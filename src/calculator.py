from .operations import *

def calculate(a, b, operator):
    match operator:
        case "+":
            return suma(a, b)
        case "-":
            return resta(a, b)
        case "*":
            return multiplicacion(a, b)
        case "/":
            return division(a, b)
        case _:
            raise ValueError(f"Operador no válido: {operator}")
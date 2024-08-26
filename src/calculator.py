import operations 

def calculate(a, b, operator):
    match operator:
        case "+":
            return operations.suma(a, b)
        case "-":
            return operations.resta(a, b)
        case "*":
            return operations.multiplicacion(a, b)
        case "/":
            return operations.division(a, b)
        case _:
            raise ValueError(f"Operador no válido: {operator}")
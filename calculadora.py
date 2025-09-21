print("Calculadora Simples")
print("Operadores disponíveis: +, -, *, /")


num1 = int(input("Digite el primer numero:"))
operacion = input("Digite la operacion (+, -, *, /):")
num2 = int(input("Digite el segundo numero:"))

3

if operacion == "+":
    resultado = num1 + num2
elif operacion  == "-":
    resultado = num1 - num2
elif operacion  == "*":
    resultado = num1 * num2
elif operacion == "/":
    if num2 != 0:
        resultado = num1 / num2
    else:
        print("Error: Division por cero no es permitida.")
        exit()

print("Resultado:", resultado)

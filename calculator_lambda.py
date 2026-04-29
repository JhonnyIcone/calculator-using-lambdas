from os import system as sys
from time import sleep

sumar = lambda a, b: a + b
restar = lambda a, b: a - b
multiplicar = lambda a, b: a * b
dividir = lambda a, b: a / b

list_operacion = ("+", "-", "*", "÷")

def mensaje_error():
    print("usa:", list_operacion[:])

while True:
    sys("clear")
    try:
        num = int(input("Introduce tu numero: "))
        num1 = int(input("Introduce tu srgundo numero: "))
        
    except ValueError as e:
        print("Solo puedes introducir numeros\n", e)
        sleep(1)
        continue
    
    operacion = input("Elige: + - * ÷: ").lower().strip()
    
    if operacion not in list_operacion:
        mensaje_error()
        sleep(1.5)
    
    elif operacion == "+" or operacion == "sumar": print("el resultado es: ", sumar(num, num1))
    elif operacion == "-" or operacion == "restar": print("el resultado es: ", restar(num, num1))
    elif operacion == "*" or operacion == "multiplicar": print("el resultado es: ", multiplicar(num, num1))
    elif operacion == "÷" or operacion == "dividir": print("el resultado es: ", dividir(num, num1))
    
    input("Pulsa cualquier tecla!")

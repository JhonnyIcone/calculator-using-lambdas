import os
import time


def draw_calculator(num):
    print(" _____________________ ")
    print("|  _________________  |")
    print("| |                 | |")
    print(f"| | {str(num):>15} | |")
    print("| |_________________| |")
    print("|  ___ ___ ___   ___  |")
    print("| | 7 | 8 | 9 | | + | |")
    print("| |___|___|___| |___| |")
    print("| | 4 | 5 | 6 | | - | |")
    print("| |___|___|___| |___| |")
    print("| | 1 | 2 | 3 | | x | |")
    print("| |___|___|___| |___| |")
    print("| | 0 | . | = | | / | |")
    print("| |___|___|___| |___| |")
    print("|_____________________|")


def sumar(a, b):
    return float(a) + float(b)

def restar(a, b):
    return float(a) - float(b)

def multiplicar(a, b):
    return float(a) * float(b)

def dividir(a, b):
    try:
        return float(a) / float(b)
    except ZeroDivisionError:
        return "Error: división entre cero"

def potencia(a, b):
    return float(a) ** float(b)

def modulo(a, b):
    try:
        return float(a) % float(b)
    except ZeroDivisionError:
        return "Error: módulo entre cero"


def main():

    while True:
        os.system("clear")

        try:
            num = float(input("Introduce un número: "))
        except ValueError:
            continue

        draw_calculator(num)

        op = input("Introduce operación (+ - * / ** %): ").strip()

        try:
            num2 = float(input("Introduce segundo número: "))
        except ValueError:
            continue

        os.system("clear")

        if op in ("+",):
            result = sumar(num, num2)

        elif op in ("-",):
            result = restar(num, num2)

        elif op in ("*", "x", "×"):
            result = multiplicar(num, num2)

        elif op in ("/", "÷"):
            result = dividir(num, num2)

        elif op == "**":
            result = potencia(num, num2)

        elif op == "%":
            result = modulo(num, num2)

        else:
            result = "Operación no válida"
            draw_calculator(result)
            time.sleep(1)
            continue

        draw_calculator(result)
        input()


main()

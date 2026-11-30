# Ejercicio 2: función EsMultiplo y comprobar si un número es múltiplo del otro


# Función que devuelve True si num1 es múltiplo de num2
def es_multiplo(num1, num2):
    if num2 == 0:
        return False
    return num1 % num2 == 0


a = int(input("Introduce el primer número: "))
b = int(input("Introduce el segundo número: "))

# Si a es múltiplo de b
if es_multiplo(a, b):
    print(f"{a} es múltiplo de {b}")
elif es_multiplo(b, a):
    print(f"{b} es múltiplo de {a}")
else:
    print("Ninguno es múltiplo del otro")

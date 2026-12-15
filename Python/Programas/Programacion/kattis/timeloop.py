texto = input().strip()
resultado = ""

for caracter in texto:
    if caracter.isupper():
        resultado = resultado + caracter

print(resultado)
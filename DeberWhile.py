numero = int(input("Ingrese un número entre 1 y 10: "))
while numero < 1 or numero > 10:
    numero = int(input("Número inválido. Ingrese un número entre 1 y 10: "))
print("Número válido ingresado:", numero)

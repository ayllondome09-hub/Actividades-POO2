
cantidad = int(input("¿Cuantos socios va a registrar? "))
socios=[]

for i in range(cantidad):
    nombre = input("Nombre del socio: ")
    saldo = float(input("Saldo: "))
    socios.append((nombre, saldo))

mayor = socios[0]
total = 0

print("Lista de socios:")
for nombre, saldo in socios:
    print(nombre, saldo)
    total += saldo
    if saldo > mayor[1]:
        mayor = (nombre, saldo)

print("Socio con mayor saldo:", mayor[0], mayor[1])
print("Saldo total:", total)



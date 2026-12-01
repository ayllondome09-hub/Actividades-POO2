# FUNCION PARA INGRESAR EL NOMBRE
def ingresar_nombre():
    nombre = input("Ingrese su nombre: ")
    return nombre


# FUNCION PARA MOSTRAR UNA PREGUNTA
def mostrar_pregunta(pregunta, a, b, c, d, correcta):
    print("\n" + pregunta)
    print("A)", a)
    print("B)", b)
    print("C)", c)
    print("D)", d)
    print("Respuesta correcta:", correcta)


# PREGUNTA 1
def pregunta_1():
    mostrar_pregunta(
        "1. ¿Qué imprime el siguiente código?\n"
        'print("ab" * 3)',
        "ab ab ab",
        "ababab",
        "ab3",
        "Error",
        "B) ababab"
    )


# PREGUNTA 2
def pregunta_2():
    mostrar_pregunta(
        "2. ¿Qué imprime el siguiente código?\n"
        'socio = {"nombre": "Ana", "saldo": 120}\n'
        'print(socio.get("correo", "Sin correo"))',
        "correo",
        "Sin correo",
        "None",
        "KeyError",
        "B) Sin correo"
    )


# PREGUNTA 3
def pregunta_3():
    mostrar_pregunta(
        "3. ¿Qué imprime el siguiente código?\n"
        "a = {1, 2, 3, 4}\n"
        "b = {3, 4, 5}\n"
        "print(len(a & b))",
        "4",
        "5",
        "3",
        "2",
        "D) 2"
    )


# PREGUNTA 4
def pregunta_4():
    mostrar_pregunta(
        "4. ¿Qué imprime el siguiente código?\n"
        'frase = "aprendo Python en TEC"\n'
        "print(len(frase.split()))",
        "4",
        "3",
        "1",
        "13",
        "A) 4"
    )


# PREGUNTA 5
def pregunta_5():
    mostrar_pregunta(
        "5. ¿Qué imprime el siguiente código?\n"
        'ciudad = "Paute y"\n'
        "print(ciudad[-1].upper())",
        "Y",
        "Error",
        "y",
        "A",
        "A) Y"
    )


# PREGUNTA 6
def pregunta_6():
    mostrar_pregunta(
        "6. ¿Qué imprime el siguiente código?\n"
        "total = 0\n"
        "n = 1\n"
        "while n <= 5:\n"
        "    total += n\n"
        "    n += 1\n"
        "print(total)",
        "21",
        "15",
        "10",
        "5",
        "B) 15"
    )


# PREGUNTA 7
def pregunta_7():
    mostrar_pregunta(
        "7. ¿Qué imprime el siguiente código?\n"
        "print([n ** 2 for n in [1, 2, 3, 4] if n % 2 == 0])",
        "[4, 16]",
        "[1, 9]",
        "[1, 4, 9, 16]",
        "[2, 4]",
        "A) [4, 16]"
    )


# PREGUNTA 8
def pregunta_8():
    mostrar_pregunta(
        "8. ¿Qué imprime el siguiente código?\n"
        "for i in range(1, 10, 3):\n"
        '    print(i, end=" ")',
        "1 3 5 7 9",
        "1 4 7 10",
        "0 3 6 9",
        "1 4 7",
        "D) 1 4 7"
    )


# PREGUNTA 9
def pregunta_9():
    mostrar_pregunta(
        "9. ¿Qué imprime el siguiente código?\n"
        "for i in range(3, 0, -1):\n"
        '    print(i, end=" ")',
        "1 2 3",
        "3 2 1 0",
        "3 2 1",
        "Nada",
        "C) 3 2 1"
    )


# PREGUNTA 10
def pregunta_10():
    mostrar_pregunta(
        "10. ¿Qué imprime el siguiente código?\n"
        "saldo = 350\n"
        "if saldo >= 1000:\n"
        '    print("Oro")\n'
        "elif saldo >= 100:\n"
        '    print("Plata")\n'
        "else:\n"
        '    print("Básica")',
        "Plata",
        "Plata\n   Básica",
        "Oro",
        "Básica",
        "A) Plata"
    )


# PREGUNTA 11
def pregunta_11():
    print("\n11. Pida cuántos socios va a registrar. Para cada uno, pida el")
    print("nombre y el saldo, y guárdelos en una lista de diccionarios.")
    print("Al final muestre: la lista de socios con su saldo alineado, el")
    print("socio con mayor saldo (recorriendo la lista) y el saldo total.")
    print("\nRespuesta correcta:")

    print("""cantidad = int(input("¿Cuantos socios va a registrar? "))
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
print("Saldo total:", total)""")

def menu_preguntas():
    while True:
        print("\n===== MENU DE PREGUNTAS =====")
        print("1. Pregunta 1")
        print("2. Pregunta 2")
        print("3. Pregunta 3")
        print("4. Pregunta 4")
        print("5. Pregunta 5")
        print("6. Pregunta 6")
        print("7. Pregunta 7")
        print("8. Pregunta 8")
        print("9. Pregunta 9")
        print("10. Pregunta 10")
        print("11. Pregunta 11")
        print("12. Regresar al menu principal")

        opcion = input("Seleccione una pregunta: ")

        if opcion == "1":
            pregunta_1()
        elif opcion == "2":
            pregunta_2()
        elif opcion == "3":
            pregunta_3()
        elif opcion == "4":
            pregunta_4()
        elif opcion == "5":
            pregunta_5()
        elif opcion == "6":
            pregunta_6()
        elif opcion == "7":
            pregunta_7()
        elif opcion == "8":
            pregunta_8()
        elif opcion == "9":
            pregunta_9()
        elif opcion == "10":
            pregunta_10()
        elif opcion == "11":
            pregunta_11()
        elif opcion == "12":
            break
        else:
            print("Opcion incorrecta")

def menu_principal():
    nombre = ""

    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1. Ingresar nombre")
        print("2. Menu de preguntas")
        print("3. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            nombre = ingresar_nombre()
            print("Bienvenido", nombre)

        elif opcion == "2":
            if nombre == "":
                print("Primero debe ingresar su nombre")
            else:
                print("\nBienvenido al menu de preguntas", nombre)
                menu_preguntas()

        elif opcion == "3":
            print("Gracias por utilizar el programa")
            break

        else:
            print("Opcion incorrecta")

menu_principal()
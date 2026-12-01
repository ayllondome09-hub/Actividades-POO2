#Declaracion de funciones
def saludar():
    print("Hola dome")
saludar()    

#Funciones con parametros

def calcular_edad(anio_nacimiento, anio_actual):
    print("Tu edad es:", anio_actual - anio_nacimiento, "años")

nacimiento = int(input("Ingrese su año de nacimiento: "))
actual = int(input("Ingrese el año actual: "))

calcular_edad(nacimiento, actual)

def calcular_iva(precio, iva):
    return precio*iva

resultado=calcular_iva(10, 0.15)
print ("El iva es:", resultado)

##Funciones con valores por defecto
def calcular_iva(precio, iva=0.15):
    return precio*iva

resultado=calcular_iva(100)
print ("El iva es:", resultado)

resultado=calcular_iva(100, 0.15)
print ("El iva es:", resultado)

#Funciones en listas
def calcular_par(numeros):
    for e in numeros:
        if e%2==0:
            print("El numero", e, "es par")
        else:
            print("El numero", e, "es impar")

lista_numeros= range(0, 1000,2)
calcular_par(lista_numeros)

lista_numeros= range(5, 0,-1)
for e in lista_numeros:
    print(e)

##Funciones con tuplas
def suma_numeros(*a):
    return sum(a)

print("La suma es:", suma_numeros(1,2,3))  

##Funciones con diccionarios
def estudiantes(**lista_estudiantes):
    suma_total=0
    for nombre, edad in lista_estudiantes.items():
     print("El estudiante", nombre, "tiene", edad, "años")
     suma_total +=edad
    print("La suma total de edades es:", suma_total)

    estudiantes(Domenica=20, Juan=25, Maria=30, Pedro=35, Luis=40, Ana=21, Sofia=22)


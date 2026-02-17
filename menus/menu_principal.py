from resueltos.ejercicio_1 import ejercicio1
from resueltos.ejercicio_2 import ejercicio2
from ejercicios.ejercicio_3 import ejercicio3
def MenuP():
    while True:
        print("menu")
        print("1: ejercicio 1")
        print("2: ejercicio 2")
        print("3: ejercicio 3")
        print("4: salir")
        op=int(input("ingrese un numero de 1-4:"))
        match (op):
            case 1:
                ejercicio1()
                print()
            case 2:
                ejercicio2()
                print()
            case 3:
                ejercicio3()
                print()
            case 4:
                print("chao")
                break
            case _:
                print("un numero de 1-4")
                print()
        
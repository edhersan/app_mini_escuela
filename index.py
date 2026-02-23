from src.clases import Persona, Estudiante, Docente, Curso
from src.menu import mostrar_menu, menu_opcion_1, menu_opcion_2, menu_opcion_3, menu_opcion_4, menu_opcion_5, menu_opcion_6, menu_opcion_7

def main(): 
    while True:
        opcion = mostrar_menu()
        if opcion is None:
            continue

        if opcion == 1:
            menu_opcion_1()

        elif opcion == 2:
            menu_opcion_2()

        elif opcion == 3:
            menu_opcion_3()       

        elif opcion == 4:
            menu_opcion_4()

        elif opcion == 5:
            menu_opcion_5()

        elif opcion == 6:
            menu_opcion_6()
        
        elif opcion == 7:
            menu_opcion_7()

        elif opcion == 8:
            print("Saliendo del sistema...")
            break

        else:
            print("Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    main()
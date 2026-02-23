
import os
import csv
import json
from src.clases import Persona, Estudiante, Docente, Curso

RUTA_ESTUDIANTES = "data/estudiantes.csv"
RUTA_DOCENTES = "data/profesores.csv"
RUTA_ESCUELA_JSON = "data/escuela.json"

def mostrar_menu():
    print("\n=== BIENVENIDO AL SISTEMA DE GESTIÓN ESCOLAR ===")
    print ("1.ver lista de estudiantes del curso")
    print ("2.ver lista de docentes del curso")
    print ("3.ver lista de aprobados/no aprobados")
    print ("4.agregar estudiante")
    print ("5.agregar docente")
    print ("6.modificar nota")
    print ("7.exportar datos a json")
    print ("8.salir")
    
    opcion = input("Elige una opción: ")

    if opcion.isdigit():
        opcion = int(opcion)
        if 1 <= opcion <= 8:
            return opcion

    print("Opción inválida. Intenta de nuevo.")
    return None

def menu_opcion_1():
    print ("====LISTA DE ESTUDIANTES====")
    if not os.path.exists(RUTA_ESTUDIANTES):
        print("No hay estudiantes registrados; no se encuentra registro.")
        return
    estudiantes = []
    with open(RUTA_ESTUDIANTES, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            est = Estudiante(row["nombre"], row["documento"], row["grupo"], float(row["nota"]))
            estudiantes.append(est)
    if not estudiantes:
        print("No hay estudiantes registrados.")
    else:
        for est in estudiantes:
            print(est.presentarse())

def menu_opcion_2():
    print ("====LISTA DE DOCENTES====")
    if not os.path.exists(RUTA_DOCENTES):
        print("No hay docentes registrados; no se encuentra registro.")
        return
    docentes = []
    with open(RUTA_DOCENTES, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            doc = Docente(row["nombre"], row["documento"], row["asignatura"])
            docentes.append(doc)
    if not docentes:
        print("No hay docentes registrados.")
    else:
        for doc in docentes:
            print(doc.presentarse())

def menu_opcion_3():
    print ("====LISTA DE APROBADOS/NO APROBADOS====")
    if not os.path.exists(RUTA_ESTUDIANTES):
        print("No hay estudiantes registrados; no se encuentra registro.")
        return
    estudiantes = []
    with open(RUTA_ESTUDIANTES, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            est = Estudiante(row["nombre"], row["documento"], row["grupo"], float(row["nota"]))
            estudiantes.append(est)
    if not estudiantes:
        print("No hay estudiantes registrados.")
    else:
        for est in estudiantes:
            estado = "Aprobado" if est.aprobo else "No aprobado"
            print(f"{est.nombre} - {estado}")

def menu_opcion_4():
    print ("====AGREGAR ESTUDIANTE====")
    nombre = input("Nombre del estudiante: ")
    documento = input("Documento del estudiante: ")
    grupo = input("Grupo del estudiante: ")
    while True:
        try:
            nota = float(input("Nota del estudiante (0-5): "))
            if 0 <= nota <= 5:
                break
            else:
                print("La nota debe estar entre 0 y 5.")
        except ValueError:
            print("Por favor, ingresa un número válido para la nota.")
    
    nuevo_estudiante = Estudiante(nombre, documento, grupo, nota)
    
    with open(RUTA_ESTUDIANTES, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if os.stat(RUTA_ESTUDIANTES).st_size == 0:  # Si el archivo está vacío, escribir encabezados
            writer.writerow(["nombre", "documento", "grupo", "nota"])
        writer.writerow([nuevo_estudiante.nombre, nuevo_estudiante.documento, nuevo_estudiante.grupo, nuevo_estudiante.nota])
    
    print(f"Estudiante {nuevo_estudiante.nombre} agregado exitosamente.")

def menu_opcion_5():
    print ("====AGREGAR DOCENTE====")
    nombre = input("Nombre del docente: ")
    documento = input("Documento del docente: ")
    asignatura = input("Asignatura que enseña el docente: ")
    
    nuevo_docente = Docente(nombre, documento, asignatura)
    
    with open(RUTA_DOCENTES, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if os.stat(RUTA_DOCENTES).st_size == 0:  # Si el archivo está vacío, escribir encabezados
            writer.writerow(["nombre", "documento", "asignatura"])
        writer.writerow([nuevo_docente.nombre, nuevo_docente.documento, nuevo_docente.asignatura])
    
    print(f"Docente {nuevo_docente.nombre} agregado exitosamente.")

def menu_opcion_6():
    print ("====MODIFICAR NOTA DE ESTUDIANTE====")
    documento = input("Documento del estudiante a modificar: ")
    
    estudiantes = []
    if os.path.exists(RUTA_ESTUDIANTES):
        with open(RUTA_ESTUDIANTES, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                est = Estudiante(row["nombre"], row["documento"], row["grupo"], float(row["nota"]))
                estudiantes.append(est)
    
    estudiante_encontrado = None
    for est in estudiantes:
        if est.documento == documento:
            estudiante_encontrado = est
            break
    
    if estudiante_encontrado is None:
        print("No se encontró un estudiante con ese documento.")
        return
    
    while True:
        try:
            nueva_nota = float(input(f"Ingresa la nueva nota para {estudiante_encontrado.nombre} (0-5): "))
            if 0 <= nueva_nota <= 5:
                break
            else:
                print("La nota debe estar entre 0 y 5.")
        except ValueError:
            print("Por favor, ingresa un número válido para la nota.")
    
    estudiante_encontrado.nota = nueva_nota
    
    with open(RUTA_ESTUDIANTES, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["nombre", "documento", "grupo", "nota"])
        for est in estudiantes:
            writer.writerow([est.nombre, est.documento, est.grupo, est.nota])
    
    print(f"Nota de {estudiante_encontrado.nombre} actualizada exitosamente.")

def menu_opcion_7():
    print ("====EXPORTAR DATOS A JSON====")
    datos = {"estudiantes": [], "docentes": []}
    
    if os.path.exists(RUTA_ESTUDIANTES):
        with open(RUTA_ESTUDIANTES, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                datos["estudiantes"].append({
                    "nombre": row["nombre"],
                    "documento": row["documento"],
                    "grupo": row["grupo"],
                    "nota": float(row["nota"])
                })
    
    if os.path.exists(RUTA_DOCENTES):
        with open(RUTA_DOCENTES, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                datos["docentes"].append({
                    "nombre": row["nombre"],
                    "documento": row["documento"],
                    "asignatura": row["asignatura"]
                })
    
    with open(RUTA_ESCUELA_JSON, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=4)
    
    print("Datos exportados exitosamente a 'escuela.json'.")
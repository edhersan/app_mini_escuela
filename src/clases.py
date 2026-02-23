class Persona:
    def __init__(self, nombre, documento):
        self.nombre = nombre
        self.documento = documento

    def presentarse(self):
        return f"Hola, soy {self.nombre} y mi documento es {self.documento}"

class Estudiante(Persona):
    def __init__(self, nombre, documento, grupo, nota):
        super().__init__(nombre, documento)
        self.grupo = grupo
        self.__nota = nota
    @property
    def nota(self):
        return self.__nota
    
    @property
    def aprobo(self):
        return self.__nota >= 3.0
    

    @nota.setter
    def nota(self, nueva):
        if 0 <= nueva <= 5:
            self.__nota = nueva
        else:
            print("❌ Nota inválida")

    
    def ver_grupo(self):
        return self.grupo
    
    def presentarse(self):
        return f"Soy {self.nombre}, estudiante del grupo {self.grupo}."


class Docente(Persona):
    def __init__(self, nombre, documento, asignatura):
        super().__init__(nombre, documento)
        self.asignatura = asignatura

    def presentarse(self):
        return f"Soy el profesor {self.nombre}, enseño {self.asignatura}."
    

class Curso:
    def __init__(self, nombre, docente):
        self.nombre = nombre
        self.docente = docente
        self.__estudiantes = []    # encapsulado


    @property
    def estudiantes(self):
        return tuple(self.__estudiantes)


    def agregar_estudiante(self, est):
        if not isinstance(est, Estudiante):
            raise TypeError("Solo se pueden agregar objetos de tipo Estudiante")
        self.__estudiantes.append(est)


    def total_estudiantes(self):
        return len(self.__estudiantes)

    def total_aprobados(self):
        return sum(1 for e in self.__estudiantes if e.aprobo)

    def promedio(self):
        if not self.__estudiantes:
            return 0
        return sum(e.nota for e in self.__estudiantes) / len(self.__estudiantes)

    def __str__(self):
        return f"Curso: {self.nombre} | Docente: {self.docente.nombre}"
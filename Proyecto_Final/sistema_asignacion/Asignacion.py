class Asignacion:
    def __init__(self, materia, horas, docente, dia, hora, aula, modulo=None):
        self.materia = materia
        self.horas = horas
        self.__docente = docente
        self.__dia = dia.strip()
        self.__hora = hora.strip()
        self.__aula = aula.strip()
        self.modulo = modulo
        self.__estado = "activa"

    @property
    def materia(self):
        return self.__materia

    @materia.setter
    def materia(self, valor):
        if not valor.strip():
            raise ValueError("La materia no puede estar vacía.")
        self.__materia = valor.strip()

    @property
    def horas(self):
        return self.__horas

    @horas.setter
    def horas(self, valor):
        if valor <= 0 or valor > 20:
            raise ValueError("Las horas deben estar entre 1 y 20.")
        self.__horas = valor

    @property
    def modulo(self):
        return self.__modulo

    @modulo.setter
    def modulo(self, valor):
        if valor not in (None, 1, 2):
            raise ValueError("El módulo debe ser None, 1 o 2.")
        self.__modulo = valor

    @property
    def docente(self):
        return self.__docente

    @property
    def dia(self):
        return self.__dia

    @property
    def hora(self):
        return self.__hora

    @property
    def aula(self):
        return self.__aula

    @property
    def estado(self):
        return self.__estado

    @property
    def activa(self):
        return self.__estado == "activa"

    def cancelar(self):
        if self.activa:
            self.__estado = "cancelada"
            self.__docente.restar_horas(self.__horas)

    def __add__(self, otra):
        if isinstance(otra, Asignacion):
            return self.__horas + otra.horas
        if isinstance(otra, (int, float)):
            return self.__horas + otra
        return NotImplemented

    def __radd__(self, valor):
        if isinstance(valor, (int, float)):
            return valor + self.__horas
        return NotImplemented

    def __mul__(self, semanas):
        if not isinstance(semanas, int) or semanas <= 0:
            raise ValueError("Las semanas deben ser un entero positivo.")
        return self.__horas * semanas

    def __eq__(self, otra):
        if not isinstance(otra, Asignacion):
            return False
        if self.__dia.lower() != otra.dia.lower() or self.__hora != otra.hora:
            return False
        if self.__modulo is not None and otra.modulo is not None and self.__modulo != otra.modulo:
            return False
        return True

    def __str__(self):
        mod = f"Módulo {self.__modulo}" if self.__modulo else "Sin módulo"
        return f"{self.__materia} ({self.__horas} h) | {self.__docente.nombre} | {self.__dia} {self.__hora} ({mod}) | {self.__aula} | {self.__estado}"

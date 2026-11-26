from ErrorAsignacion import ErrorAsignacion
from Persona import Persona


class Docente(Persona):
    def __init__(self, nombre, correo, perfiles, horas_maximas):
        super().__init__(nombre, correo)
        self.perfiles = perfiles
        self.horas_maximas = horas_maximas
        self.__horas_asignadas = 0

    @property
    def perfiles(self):
        return set(self.__perfiles)

    @perfiles.setter
    def perfiles(self, valores):
        limpios = {p.strip().lower() for p in valores if p.strip()}
        if not limpios:
            raise ValueError("Debe tener al menos un perfil.")
        self.__perfiles = limpios

    @property
    def horas_maximas(self):
        return self.__horas_maximas

    @horas_maximas.setter
    def horas_maximas(self, valor):
        if valor <= 0 or valor > 40:
            raise ValueError("Las horas máximas deben estar entre 1 y 40.")
        self.__horas_maximas = valor

    @property
    def horas_asignadas(self):
        return self.__horas_asignadas

    def tiene_perfil(self, perfil):
        return perfil.strip().lower() in self.__perfiles

    def sumar_horas(self, horas):
        if self.__horas_asignadas + horas > self.__horas_maximas:
            raise ErrorAsignacion(
                "CARGA_EXCEDIDA",
                f"{self.nombre} excede su límite de {self.__horas_maximas} h.",
            )
        self.__horas_asignadas += horas

    def restar_horas(self, horas):
        self.__horas_asignadas = max(0, self.__horas_asignadas - horas)

    def describir(self):
        perfiles = ", ".join(sorted(self.__perfiles))
        return f"[Docente] {self.nombre} | Perfiles: {perfiles} | Carga: {self.__horas_asignadas}/{self.__horas_maximas} h"

    def obtener_permisos(self):
        return ["ver_horarios", "ver_mi_carga"]

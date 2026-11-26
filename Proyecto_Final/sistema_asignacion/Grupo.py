from Asignacion import Asignacion
from ErrorAsignacion import ErrorAsignacion


class Grupo:
    ESTADOS = ("draft", "review", "final", "archived")

    def __init__(self, codigo, carrera, estado="draft"):
        self.__codigo = codigo.strip().upper()
        self.__carrera = carrera.strip()
        self.estado = estado
        self.__asignaciones = []

    @property
    def codigo(self):
        return self.__codigo

    @property
    def carrera(self):
        return self.__carrera

    @property
    def estado(self):
        return self.__estado

    @estado.setter
    def estado(self, valor):
        estado = valor.strip().lower()
        if estado not in self.ESTADOS:
            raise ValueError("Estado de grupo inválido.")
        self.__estado = estado

    def _validar_acceso(self, coordinador):
        if not coordinador.puede_gestionar(self.__carrera):
            raise ErrorAsignacion(
                "PERMISO_DENEGADO",
                f"{coordinador.nombre} no coordina {self.__carrera}.",
            )
        if self.__estado in ("final", "archived"):
            raise ErrorAsignacion(
                "GRUPO_CERRADO",
                f"El grupo {self.__codigo} está en estado {self.__estado}.",
            )

    def asignar(self, coordinador, materia, perfil_req, horas, docente, dia, hora, aula, modulo=None):
        self._validar_acceso(coordinador)
        if not docente.tiene_perfil(perfil_req):
            raise ErrorAsignacion(
                "PERFIL_INCOMPATIBLE",
                f"{docente.nombre} no tiene perfil de {perfil_req}.",
            )
        nueva = Asignacion(materia, horas, docente, dia, hora, aula, modulo)
        for activa in self.activas():
            if activa == nueva:
                raise ErrorAsignacion(
                    "CONFLICTO_HORARIO",
                    f"Choque en {dia} {hora} para {self.__codigo}.",
                )
        docente.sumar_horas(horas)
        self.__asignaciones.append(nueva)
        return nueva

    def cancelar(self, coordinador, materia):
        self._validar_acceso(coordinador)
        objetivo = materia.strip().lower()
        for a in self.activas():
            if a.materia.lower() == objetivo:
                a.cancelar()
                return a
        raise ErrorAsignacion("NO_ENCONTRADA", f"No hay asignación activa para {materia}.")

    def activas(self):
        return [a for a in self.__asignaciones if a.activa]

    def historial(self):
        return list(self.__asignaciones)

    def horas_totales(self):
        total = 0
        for a in self.activas():
            total = total + a
        return total

    def __str__(self):
        return f"Grupo {self.__codigo} ({self.__carrera}) [{self.__estado}]"

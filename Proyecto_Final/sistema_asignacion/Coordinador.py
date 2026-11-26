from Persona import Persona


class Coordinador(Persona):
    def __init__(self, nombre, correo, carrera):
        super().__init__(nombre, correo)
        self.carrera = carrera

    @property
    def carrera(self):
        return self.__carrera

    @carrera.setter
    def carrera(self, valor):
        if not valor.strip():
            raise ValueError("La carrera no puede estar vacía.")
        self.__carrera = valor.strip()

    def puede_gestionar(self, carrera):
        return carrera.strip().lower() == self.__carrera.lower()

    def describir(self):
        return f"[Coordinador] {self.nombre} | Carrera: {self.__carrera}"

    def obtener_permisos(self):
        return ["ver_horarios", "asignar_clases", "cancelar_clases"]

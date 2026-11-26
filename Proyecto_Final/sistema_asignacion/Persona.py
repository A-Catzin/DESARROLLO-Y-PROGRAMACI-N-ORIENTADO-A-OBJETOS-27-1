class Persona:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor.strip():
            raise ValueError("El nombre no puede estar vacío.")
        self.__nombre = valor.strip()

    @property
    def correo(self):
        return self.__correo

    @correo.setter
    def correo(self, valor):
        correo = valor.strip()
        if "@" not in correo or "." not in correo.split("@")[-1]:
            raise ValueError("Correo no válido.")
        self.__correo = correo

    def describir(self):
        return f"{self.__nombre} ({self.__correo})"

    def obtener_permisos(self):
        return ["ver_horarios"]

    def __str__(self):
        return self.describir()

import unittest

from Asignacion import Asignacion
from Coordinador import Coordinador
from Docente import Docente
from ErrorAsignacion import ErrorAsignacion
from Grupo import Grupo
from Persona import Persona


class TestSistema(unittest.TestCase):
    def setUp(self):
        self.coord = Coordinador("Laura Méndez", "laura@uni.edu.mx", "Ing. Sistemas")
        self.coord_otro = Coordinador("Roberto Díaz", "roberto@uni.edu.mx", "Derecho")
        self.doc1 = Docente("Carlos Hernández", "carlos@uni.edu.mx", ["Programación", "Bases de Datos"], 10)
        self.doc2 = Docente("Elena Torres", "elena@uni.edu.mx", ["Redes"], 12)
        self.grupo = Grupo("ISC-7A", "Ing. Sistemas")

    def test_encapsulamiento_raise(self):
        with self.assertRaises(ValueError):
            self.doc1.correo = "correo_mal"
        with self.assertRaises(ValueError):
            self.doc1.horas_maximas = -3
        with self.assertRaises(ValueError):
            self.grupo.estado = "otro"
        with self.assertRaises(ValueError):
            Asignacion("POO", 4, self.doc1, "Lunes", "08:00-10:00", "Lab 1", 3)

    def test_herencia_y_polimorfismo(self):
        self.assertIsInstance(self.doc1, Persona)
        self.assertIsInstance(self.coord, Persona)
        self.assertIn("[Docente]", self.doc1.describir())
        self.assertIn("[Coordinador]", self.coord.describir())
        self.assertIn("asignar_clases", self.coord.obtener_permisos())
        self.assertNotIn("asignar_clases", self.doc1.obtener_permisos())

    def test_sobrecarga_operadores(self):
        a1 = Asignacion("POO", 6, self.doc1, "Lunes", "08:00-10:00", "Lab 1", 1)
        a2 = Asignacion("BD", 4, self.doc1, "Lunes", "08:00-10:00", "Lab 1", 2)
        a_sin = Asignacion("Redes", 4, self.doc2, "Lunes", "08:00-10:00", "Aula 2")

        self.assertFalse(a1 == a2)
        self.assertTrue(a1 == a_sin)
        self.assertEqual(a1 + a2, 10)
        self.assertEqual(2 + a1, 8)
        self.assertEqual(a1 * 14, 84)
        with self.assertRaises(ValueError):
            _ = a1 * 0

    def test_reglas_de_negocio_y_errores(self):
        self.grupo.asignar(self.coord, "POO", "Programación", 6, self.doc1, "Lunes", "08:00-10:00", "Lab 1", 1)
        self.grupo.asignar(self.coord, "BD", "Bases de Datos", 4, self.doc1, "Lunes", "08:00-10:00", "Lab 1", 2)

        with self.assertRaises(ErrorAsignacion) as e1:
            self.grupo.asignar(self.coord, "Redes", "Redes", 4, self.doc2, "Lunes", "08:00-10:00", "Aula 1", 1)
        self.assertEqual(e1.exception.codigo, "CONFLICTO_HORARIO")

        with self.assertRaises(ErrorAsignacion) as e2:
            self.grupo.asignar(self.coord, "Redes", "Redes", 4, self.doc1, "Martes", "10:00-12:00", "Aula 1")
        self.assertEqual(e2.exception.codigo, "PERFIL_INCOMPATIBLE")

        with self.assertRaises(ErrorAsignacion) as e3:
            self.grupo.asignar(self.coord, "Estructuras", "Programación", 4, self.doc1, "Martes", "10:00-12:00", "Aula 1")
        self.assertEqual(e3.exception.codigo, "CARGA_EXCEDIDA")

    def test_permisos_grupo_cerrado_y_cancelacion(self):
        with self.assertRaises(ErrorAsignacion) as e_perm:
            self.grupo.asignar(self.coord_otro, "POO", "Programación", 6, self.doc1, "Lunes", "08:00-10:00", "Lab 1")
        self.assertEqual(e_perm.exception.codigo, "PERMISO_DENEGADO")

        self.grupo.asignar(self.coord, "POO", "Programación", 6, self.doc1, "Lunes", "08:00-10:00", "Lab 1", 1)
        cancelada = self.grupo.cancelar(self.coord, "POO")
        self.assertFalse(cancelada.activa)
        self.assertEqual(self.doc1.horas_asignadas, 0)

        self.grupo.asignar(self.coord, "POO", "Programación", 6, self.doc1, "Lunes", "08:00-10:00", "Lab 2", 1)
        self.assertEqual(len(self.grupo.historial()), 2)
        self.assertEqual(self.grupo.horas_totales(), 6)

        self.grupo.estado = "final"
        with self.assertRaises(ErrorAsignacion) as e_cer:
            self.grupo.asignar(self.coord, "BD", "Bases de Datos", 4, self.doc1, "Martes", "10:00-12:00", "Lab 2")
        self.assertEqual(e_cer.exception.codigo, "GRUPO_CERRADO")


if __name__ == "__main__":
    unittest.main()

# Tecnológico Universitario Playacar

## Ingeniería en Sistemas Computacionales

**Asignatura:** Desarrollo y Programación Orientado a Objetos 27-1

**Proyecto Final:** Sistema de Asignación de Clases

\anchos{11.59|4.0}
| **INTEGRANTE DEL EQUIPO** | **MATRÍCULA** |
|---|---|
| ANGEL RICARDO TEH CATZIN | 7433 |
| ALEJANDRO RAMIREZ PEREZ | 7507 |
| EVER LOPEZ PANTI | 7335 |

\anchos{5.5|10.09}
| **DATO ACADÉMICO** | **INFORMACIÓN** |
|---|---|
| **DOCENTE** | EMMANUEL ANDRES MARTINEZ LOPEZ |
| **CARRERA** | Ing. Sistemas Computacionales |
| **CUATRIMESTRE** | 7MO Cuatrimestre |
| **FECHA DE ENTREGA** | 26 de noviembre de 2026 |

\pagebreak

# 1. Levantamiento del Caso Real y Planteamiento del Problema

En la coordinación académica universitaria, la planeación de cada cuatrimestre requiere asignar materias, docentes, bloques horarios y aulas a cada grupo. Cuando este control se realiza de forma manual o en hojas de cálculo aisladas, se presentan fallos operativos constantes:

- **Cruces de horario:** un mismo grupo o docente queda asignado a dos materias traslapadas en el mismo día y módulo.
- **Incompatibilidad de perfil:** se asigna una materia a un docente que no cuenta con el perfil académico requerido.
- **Sobrecarga docente:** se superan las horas semanales máximas permitidas para un profesor.
- **Accesos fuera de alcance y cambios en grupos cerrados:** un coordinador modifica grupos de otra carrera o altera grupos en estado `final` o `archived`.
- **Pérdida de historial:** al cancelar una clase se borra el registro en lugar de conservar la trazabilidad mientras se libera el horario.

**Alcance de la solución:** Implementar un sistema modular en Python (1 clase por archivo) ejecutable en terminal que modele el núcleo real de asignación académica, proteja la integridad de los datos mediante encapsulamiento (`@property` y `raise`), aplique herencia, polimorfismo y sobrecarga lógica de operadores (`==`, `+`, `*`), y controle todas las reglas de negocio mediante la excepción personalizada `ErrorAsignacion` y bloques `try-except`.

# 2. Especificación de Requisitos

## 2.1 Requisitos Funcionales (RF)

\anchos{1.5|3.8|10.29}
| **ID** | **Requisito Funcional** | **Descripción** |
|---|---|---|
| **RF-01** | **Personal y roles** | Modelar personal académico con herencia (`Persona` hacia `Docente` y `Coordinador`), mostrando descripción y permisos propios según el rol. |
| **RF-02** | **Validación con encapsulamiento** | Validar nombres, correos, perfiles, horas máximas, módulos (`None`, `1`, `2`) y estados de grupo mediante `@property` y setters con `raise ValueError`. |
| **RF-03** | **Asignación validada de clases** | Permitir al coordinador asignar una materia, horas, docente, día, horario, aula y módulo a un grupo verificando las reglas de negocio. |
| **RF-04** | **Detección de choques con módulos** | Comparar asignaciones mediante el operador `==` (`__eq__`), permitiendo coexistir a los módulos `1` y `2` distintos en el mismo horario. |
| **RF-05** | **Cálculo de horas con sobrecarga** | Sumar horas entre asignaciones con `+` (`__add__` / `__radd__`) y calcular el total cuatrimestral con `*` (`__mul__`). |
| **RF-06** | **Cancelación con historial** | Permitir cancelar una asignación activa liberando las horas del docente y el horario del grupo, conservando el registro en el historial. |

## 2.2 Requisitos No Funcionales (RNF)

\anchos{1.6|4.0|9.99}
| **ID** | **Requisito No Funcional** | **Criterio de Cumplimiento** |
|---|---|---|
| **RNF-01** | **Modularidad (1 clase = 1 archivo)** | Cada una de las 6 clases del sistema reside en su propio archivo `.py` y se integra desde `main.py` con importaciones limpias. |
| **RNF-02** | **Estabilidad ante errores** | El programa se ejecuta en terminal sin fallos; toda regla incumplida o entrada inválida se captura limpiamente con `try-except`. |
| **RNF-03** | **Sin dependencias externas** | Ejecución en Python 3 estándar sin librerías externas, verificada mediante pruebas unitarias automatizadas (`unittest`). |

\pagebreak

# 3. Reglas de Negocio (RN)

\anchos{1.6|4.2|9.79}
| **Código** | **Regla de Negocio** | **Aplicación en el Sistema** |
|---|---|---|
| **RN-01** | **Alcance por carrera** | Un coordinador únicamente puede asignar o cancelar clases en grupos de su propia carrera (`PERMISO_DENEGADO`). |
| **RN-02** | **Estado editable del grupo** | Solo se permiten cambios en grupos con estado `draft` o `review`. Los estados `final` y `archived` rechazan mutaciones (`GRUPO_CERRADO`). |
| **RN-03** | **Perfil docente compatible** | El docente debe contar con el perfil requerido por la materia antes de registrar la clase (`PERFIL_INCOMPATIBLE`). |
| **RN-04** | **Tope de carga horaria** | Las horas semanales asignadas no pueden superar `horas_maximas` del docente (`CARGA_EXCEDIDA`). |
| **RN-05** | **Conflictos de horario y módulos** | Dos asignaciones en el mismo día y hora chocan si comparten módulo o si alguna tiene `modulo = None`; los módulos `1` y `2` distintos no chocan (`CONFLICTO_HORARIO`). |
| **RN-06** | **Cancelación sin borrado físico** | Cancelar cambia el estado a `cancelada`, resta las horas al docente y mantiene el registro en `historial()`. |

# 4. Análisis: Objetos Identificados y Diagrama de Casos de Uso

## 4.1 Lista de Clases del Dominio (6 Clases)

\anchos{3.9|4.6|7.09}
| **Clase / Archivo** | **Atributos (+ Público / - Privado)** | **Responsabilidades Principales** |
|---|---|---|
| **ErrorAsignacion** (`ErrorAsignacion.py`) | `+ codigo` ¶ `+ mensaje` | Excepción personalizada que hereda de `Exception` para identificar errores de negocio. |
| **Persona** (`Persona.py`) | `- __nombre` ¶ `- __correo` | Superclase con validación por `@property`/`raise ValueError` y métodos polimórficos `describir()` y `obtener_permisos()`. |
| **Docente** (`Docente.py`) | `- __perfiles` ¶ `- __horas_maximas` ¶ `- __horas_asignadas` | Hereda de `Persona` (`super()`), valida perfiles y límite de carga horaria, y sobrescribe métodos polimórficos. |
| **Coordinador** (`Coordinador.py`) | `- __carrera` | Hereda de `Persona` (`super()`), valida alcance sobre la carrera asignada y sobrescribe permisos. |
| **Asignacion** (`Asignacion.py`) | `- __materia`, `- __horas` ¶ `- __docente`, `- __modulo` ¶ `- __dia`, `- __hora`, `- __aula`, `- __estado` | Modela la clase asignada, ejecuta `cancelar()` y sobrecarga `+` (`__add__`/`__radd__`), `*` (`__mul__`) y `==` (`__eq__`). |
| **Grupo** (`Grupo.py`) | `+ ESTADOS` ¶ `- __codigo`, `- __carrera` ¶ `- __estado`, `- __asignaciones` | Coordina validaciones de permisos, estado, perfil, choques y carga; calcula `horas_totales()` con `+` y conserva el historial. |

\pagebreak

## 4.2 Diagrama 1 — Diagrama de Casos de Uso

![Figura 1. Diagrama de Casos de Uso del Sistema de Asignación de Clases.](img/casos_uso.png){ancho=13.5}

# 5. Diseño: Diagrama de Clases UML

## 5.1 Diagrama 2 — Diagrama de Clases UML (+ Público / - Privado)

![Figura 2. Diagrama de Clases UML del Sistema de Asignación de Clases.](img/diagrama_clases.png){ancho=14.6}

\pagebreak

## 5.2 Diagrama 3 — Diagrama de Flujo (Proceso de Asignación)

El siguiente diagrama representa el flujo paso a paso del método `Grupo.asignar(...)` con simbología estándar (óvalos de inicio/fin, paralelogramo de entrada, rombos de decisión y rectángulos de proceso) y su manejo controlado de excepciones mediante `ErrorAsignacion`:

![Figura 3. Diagrama de Flujo del proceso de asignación de clases y manejo de excepciones.](img/diagrama_flujo.png){ancho=13.5}

\pagebreak

# 6. Implementación y Pruebas en Vivo

## 6.1 Estructura Modular del Código (Proyecto_Final/sistema_asignacion/)

\anchos{4.2|11.39}
| **Archivo** | **Contenido y Rol en la Arquitectura** |
|---|---|
| `ErrorAsignacion.py` | Clase de excepción personalizada `ErrorAsignacion(Exception)`. |
| `Persona.py` | Superclase base con encapsulamiento y polimorfismo. |
| `Docente.py` | Subclase de `Persona` con control de perfiles y horas asignadas. |
| `Coordinador.py` | Subclase de `Persona` con control de alcance por carrera. |
| `Asignacion.py` | Entidad de asignación con `cancelar()` y sobrecarga de `+`, `*` y `==`. |
| `Grupo.py` | Orquestador de reglas de negocio, historial y suma de horas. |
| `main.py` | Punto de entrada en terminal con menú interactivo y demostración (`--demo`). |
| `test_sistema.py` | Batería de 5 pruebas unitarias (`unittest`) sobre casos válidos y errores. |

## 6.2 Captura de Ejecución y Validación en Vivo

![Figura 4. Ejecución de pruebas unitarias (unittest) y demostración automática en terminal.](img/captura_ejecucion.png){ancho=13.5}

\pagebreak

# 7. Evidencia del Levantamiento del Caso Real

Las siguientes capturas documentan el levantamiento realizado directamente sobre la operación actual de Coordinación Académica, donde la planeación de horarios, materias, docentes y aulas se gestiona mediante múltiples hojas de cálculo dispersas en Google Drive:

![Figura 5. Evidencia del levantamiento: carpeta de Google Drive de Coordinación con múltiples hojas de cálculo y copias de horarios.](img/evidencia_drive_coordinacion.png){ancho=14.8}

![Figura 6. Evidencia del levantamiento: formato actual en hoja de cálculo para asignar materias, docentes, horarios y aulas.](img/evidencia_horario_excel.png){ancho=14.8}

# Guía Rápida de Archivos `.py` · Sistema de Asignación de Clases

Esta guía resume **para qué sirve cada archivo** en `Proyecto_Final/sistema_asignacion/`, qué relación o **tipo de herencia** tiene cada clase y en dónde está cada concepto de POO para tenerlo a la mano en la exposición.

---

## 1. Resumen General de los 8 Archivos

| Archivo | Clase / Rol | ¿Es hija o padre? | Tipo de Herencia / Relación | Conceptos POO que aplica |
| :--- | :--- | :--- | :--- | :--- |
| [ErrorAsignacion.py](<../sistema_asignacion/ErrorAsignacion.py>) | `ErrorAsignacion` | **Hija** de `Exception` | **Herencia simple** (extiende la excepción base de Python) | Excepción personalizada + `super().__init__()` |
| [Persona.py](<../sistema_asignacion/Persona.py>) | `Persona` | **Superclase (Padre)** | **Herencia jerárquica** (tiene 2 subclases: `Docente` y `Coordinador`) | Encapsulamiento (`__`, `@property`/`raise`) + métodos base para polimorfismo |
| [Docente.py](<../sistema_asignacion/Docente.py>) | `Docente` | **Hija** de `Persona` | **Herencia simple** (desde el punto de vista de la subclase) / parte de la **jerarquía** de `Persona` | Herencia con `super()`, polimorfismo, validación con `ErrorAsignacion` |
| [Coordinador.py](<../sistema_asignacion/Coordinador.py>) | `Coordinador` | **Hija** de `Persona` | **Herencia simple** / parte de la **jerarquía** de `Persona` | Herencia con `super()`, polimorfismo y validación de carrera |
| [Asignacion.py](<../sistema_asignacion/Asignacion.py>) | `Asignacion` | **Clase independiente** (no hereda de otra) | **Asociación** con `Docente` (guarda al docente asignado) | `@property`/`raise`, estado `"activa"`/`"cancelada"`, sobrecarga de `+`, `*` y `==` |
| [Grupo.py](<../sistema_asignacion/Grupo.py>) | `Grupo` | **Clase independiente** (no hereda de otra) | **Agregación** (`Grupo` contiene una lista de objetos `Asignacion`) y **dependencia** de `Coordinador` y `ErrorAsignacion` | Orquestación de reglas de negocio, historial y suma con `+` |
| [main.py](<../sistema_asignacion/main.py>) | Script principal | No define clases | Importa `Asignacion`, `Coordinador`, `Docente`, `ErrorAsignacion` y `Grupo` | Instanciación de objetos, menú en terminal, `--demo` y bloques `try-except` |
| [test_sistema.py](<../sistema_asignacion/test_sistema.py>) | `TestSistema` | **Hija** de `unittest.TestCase` | **Herencia simple** de la librería estándar `unittest` | 5 pruebas automatizadas (casos válidos y errores esperados) |

---

## 2. Mapa Rápido de Herencia y Relaciones

```text
Exception (Python)
 └── ErrorAsignacion      [Herencia simple]

Persona (Superclase)      [Herencia jerárquica: un padre -> dos hijos]
 ├── Docente              [Hereda de Persona con super()]
 └── Coordinador          [Hereda de Persona con super()]

Grupo ──(contiene 0..*)──> Asignacion ──(imparte 1)──> Docente
  │                            [Agregación y Asociación]
  └──(lanza)──> ErrorAsignacion
```

- **¿Por qué decimos que es Herencia Jerárquica?** Porque **una sola superclase (`Persona`)** sirve de base para **varias subclases (`Docente` y `Coordinador`)**. Si te preguntan por una hija en específico (por ejemplo `Docente(Persona)`), su relación individual es **herencia simple** porque solo tiene un padre.
- **¿Por qué `Grupo` y `Asignacion` no heredan de `Persona`?** Porque un grupo o una asignación **no "son una" persona**. Entre ellos hay **agregación** (`Grupo` guarda una lista `self.__asignaciones`) y **asociación** (`Asignacion` referencia a un `Docente`).

---

## 3. Ficha Archivo por Archivo (Cómo Funciona Cada Uno)

### 1. [ErrorAsignacion.py](<../sistema_asignacion/ErrorAsignacion.py>)
- **Para qué sirve:** Representar errores propios de las reglas de la escuela en lugar de usar errores genéricos.
- **Herencia:** Hereda de `Exception` (`class ErrorAsignacion(Exception):`).
- **Cómo funciona:** Recibe un `codigo` (ej. `"CARGA_EXCEDIDA"`, `"CONFLICTO_HORARIO"`) y un `mensaje`, los guarda como atributos públicos (`self.codigo`, `self.mensaje`) y llama a `super().__init__(f"[{codigo}] {mensaje}")` para formatear el texto de la excepción.

### 2. [Persona.py](<../sistema_asignacion/Persona.py>)
- **Para qué sirve:** Ser el molde común de todo el personal académico para no repetir `nombre` y `correo` en `Docente` y `Coordinador`.
- **Herencia:** Es la **clase padre (superclase)**.
- **Cómo funciona:**
  - Encapsula `self.__nombre` y `self.__correo` usando `@property` y `@setter` que lanzan `raise ValueError(...)` si el nombre está vacío o si el correo no tiene `@` y `.` en el dominio.
  - Define los métodos base `describir()` y `obtener_permisos()` (devuelve `["ver_horarios"]`) y `__str__()` para que sus subclases apliquen polimorfismo.

### 3. [Docente.py](<../sistema_asignacion/Docente.py>)
- **Para qué sirve:** Representar a cada profesor con sus perfiles aptos, su tope de horas semanales y las horas que lleva asignadas.
- **Herencia:** Hija de `Persona` (`class Docente(Persona):`). Llama a `super().__init__(nombre, correo)`.
- **Cómo funciona:**
  - Encapsula `self.__perfiles` (normalizados en minúsculas; `raise ValueError` si queda vacío), `self.__horas_maximas` (`raise ValueError` si es `<= 0` o `> 40`) y `self.__horas_asignadas` (inicia en `0`, solo lectura con `@property`).
  - `tiene_perfil(perfil)`: revisa si el docente puede dar la materia.
  - `sumar_horas(horas)`: si `horas_asignadas + horas > horas_maximas`, lanza `ErrorAsignacion("CARGA_EXCEDIDA", ...)`; si alcanza, suma las horas.
  - `restar_horas(horas)`: descuenta horas cuando se cancela una clase (nunca baja de `0`).
  - **Polimorfismo:** sobrescribe `describir()` y `obtener_permisos()` (`["ver_horarios", "ver_mi_carga"]`).

### 4. [Coordinador.py](<../sistema_asignacion/Coordinador.py>)
- **Para qué sirve:** Representar al coordinador académico que solo puede administrar grupos de su carrera.
- **Herencia:** Hija de `Persona` (`class Coordinador(Persona):`). Llama a `super().__init__(nombre, correo)`.
- **Cómo funciona:**
  - Encapsula `self.__carrera` con `@property`/`@setter` (`raise ValueError` si está vacía).
  - `puede_gestionar(carrera)`: compara carreras sin importar mayúsculas/minúsculas.
  - **Polimorfismo:** sobrescribe `describir()` y `obtener_permisos()` (`["ver_horarios", "asignar_clases", "cancelar_clases"]`).

### 5. [Asignacion.py](<../sistema_asignacion/Asignacion.py>)
- **Para qué sirve:** Representar una clase asignada (materia, horas, docente, día, horario, aula, módulo opcional `1`/`2`/`None` y estado `"activa"`/`"cancelada"`).
- **Herencia:** No hereda de ninguna clase; tiene asociación directa con el objeto `Docente` que imparte la clase.
- **Cómo funciona:**
  - Valida con `@property`/`@setter` y `raise ValueError` que `materia` no esté vacía, `horas` esté entre `1` y `20` y `modulo` sea `None`, `1` o `2`.
  - `cancelar()`: si está activa, cambia su estado a `"cancelada"` y llama a `self.__docente.restar_horas(self.__horas)` para liberar la carga sin borrar el registro.
  - **Sobrecarga de operadores:**
    - `__add__` y `__radd__` (`+`): suma las horas semanales entre dos asignaciones o contra un acumulado numérico (`0 + a1 + a2`).
    - `__mul__` (`*`): multiplica las horas semanales por el número de semanas del cuatrimestre (`a1 * 14`), validando entero positivo con `raise ValueError`.
    - `__eq__` (`==`): compara dos asignaciones para detectar si chocan en horario (mismo día y hora; si ambas tienen módulos distintos `1` y `2`, devuelve `False` porque pueden coexistir; si comparten módulo o alguna tiene `None`, devuelve `True`).

### 6. [Grupo.py](<../sistema_asignacion/Grupo.py>)
- **Para qué sirve:** Administrar un grupo académico (`ISC-7A`, `ISC-7B`), validar todas las reglas al asignar o cancelar clases y guardar el historial.
- **Herencia:** No hereda; contiene objetos `Asignacion` (agregación) y valida permisos con `Coordinador`.
- **Cómo funciona:**
  - `ESTADOS = ("draft", "review", "final", "archived")` validados en `@estado.setter` con `raise ValueError`.
  - `_validar_acceso(coordinador)`: lanza `ErrorAsignacion("PERMISO_DENEGADO", ...)` si el coordinador es de otra carrera y `ErrorAsignacion("GRUPO_CERRADO", ...)` si el grupo está en `"final"` o `"archived"`.
  - `asignar(...)`: ejecuta las validaciones en orden (acceso -> perfil compatible -> crear `Asignacion` -> choque de horario usando `==` -> sumar horas al docente -> guardar en `self.__asignaciones`).
  - `cancelar(coordinador, materia)`: busca la asignación activa por nombre de materia, llama a `a.cancelar()` (conservando el historial) o lanza `ErrorAsignacion("NO_ENCONTRADA", ...)`.
  - `activas()`, `historial()` y `horas_totales()` (suma las activas usando el operador `+`).

### 7. [main.py](<../sistema_asignacion/main.py>)
- **Para qué sirve:** Punto de entrada en terminal. Crea los objetos de prueba y ofrece la demostración automática (`python3 Proyecto_Final/sistema_asignacion/main.py --demo`) y el menú interactivo (`python3 Proyecto_Final/sistema_asignacion/main.py`).
- **Cómo funciona:**
  - `crear_datos()`: instancia a los coordinadores (`Eslivet Aguilar` de `Ing. Sistemas` y `Brayan Sayas` de `Administración`), docentes (`Carlos Hernández` y `Elena Torres`) y grupos (`ISC-7A`, `ISC-7B`).
  - `ver_personal(lista)`: recorre coordinadores y docentes en un mismo `for` demostrando polimorfismo (`p.describir()` y `p.obtener_permisos()`).
  - `ejecutar_demo()`: prueba validaciones con `raise ValueError`, asignaciones válidas en módulos `1` y `2`, sobrecarga (`==`, `+`, `*`), los 5 errores controlados con `try-except ErrorAsignacion`, y la cancelación que libera horas y permite reasignar conservando el historial.
  - `menu()`: interfaz de texto con opciones `1` a `5` y `0` para salir, protegiendo las entradas con `try-except`.

### 8. [test_sistema.py](<../sistema_asignacion/test_sistema.py>)
- **Para qué sirve:** Verificar automáticamente con `unittest` que ninguna regla se rompa al hacer cambios.
- **Herencia:** `TestSistema` hereda de `unittest.TestCase` (herencia simple).
- **Cómo funciona:** Ejecuta 5 pruebas (`test_encapsulamiento_raise`, `test_herencia_y_polimorfismo`, `test_sobrecarga_operadores`, `test_reglas_de_negocio_y_errores`, `test_permisos_grupo_cerrado_y_cancelacion`) comprobando tanto los casos exitosos como las excepciones esperadas con `assertRaises`.

---

## 4. Acordeón para Preguntas en la Exposición

| Si el profesor pregunta... | Respuesta directa y ubicación |
| :--- | :--- |
| **¿Dónde hay herencia y `super()`?** | En [Docente.py](<../sistema_asignacion/Docente.py#L5-L7>) y [Coordinador.py](<../sistema_asignacion/Coordinador.py#L4-L6>) (heredan de `Persona`) y en [ErrorAsignacion.py](<../sistema_asignacion/ErrorAsignacion.py#L1-L5>) (hereda de `Exception`). |
| **¿Dónde hay polimorfismo?** | En [Persona.py](<../sistema_asignacion/Persona.py#L27-L31>), sobrescrito en `Docente` y `Coordinador` (`describir()` y `obtener_permisos()`), y recorrido en `ver_personal()` en [main.py](<../sistema_asignacion/main.py#L20-L24>). |
| **¿Dónde hay encapsulamiento con `raise`?** | En todos los setters `@property`: por ejemplo `Persona.correo` ([Persona.py](<../sistema_asignacion/Persona.py#L20-L25>)), `Docente.horas_maximas` ([Docente.py](<../sistema_asignacion/Docente.py#L27-L31>)) y `Grupo.estado` ([Grupo.py](<../sistema_asignacion/Grupo.py#L26-L31>)). |
| **¿Dónde hay sobrecarga de operadores?** | En [Asignacion.py](<../sistema_asignacion/Asignacion.py#L71-L95>): `+` (`__add__`/`__radd__` para sumar horas), `*` (`__mul__` para horas por semanas) y `==` (`__eq__` para detectar choques con módulos). |
| **¿Dónde está la excepción personalizada y el `try-except`?** | La clase en [ErrorAsignacion.py](<../sistema_asignacion/ErrorAsignacion.py#L1-L5>), se lanza con `raise` en `Docente` y `Grupo`, y se atrapa con `try-except` en [main.py](<../sistema_asignacion/main.py#L31-L65>). |

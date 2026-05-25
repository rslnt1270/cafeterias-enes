---
title: "Especificación de Requerimientos de Software — Sistema de Gestión de Cafeterías con Encuestas QR"
subtitle: "ENES Morelia, UNAM"
author:
  - Mijangos Pimienta, Pablo Adolfo — Cuenta [pendiente]
  - Ortega Mendoza, Roman Yair — Cuenta 316197595
  - Humberto [Apellido Apellido] — Cuenta [pendiente]
date: "24 de mayo de 2026"
lang: es
documentclass: article
fontsize: 12pt
geometry: margin=2.5cm
toc: true
toc-depth: 3
---

# Portada

**Universidad Nacional Autónoma de México**
**Escuela Nacional de Estudios Superiores — Unidad Morelia**

**Curso:** Administración de Proyectos (Desarrollo de Software)
**Profesor:** [Nombre del profesor del curso]
**Semestre:** 2026-2
**Fecha:** 24 de mayo de 2026
**Versión:** 0.1 (borrador para revisión interna)

**Equipo de desarrollo:**

| Nombre | Cuenta |
|---|---|
| Mijangos Pimienta, Pablo Adolfo | [pendiente] |
| Ortega Mendoza, Roman Yair | 316197595 |
| Humberto [Apellido Apellido] | [pendiente] |

> Documento elaborado siguiendo la plantilla **IEEE 830 / IEEE 29148**.

---

# Historial de versiones

| Versión | Fecha | Autor | Descripción |
|---|---|---|---|
| 0.1 | 2026-05-24 | Equipo de desarrollo | Versión inicial — borrador para revisión interna. |
| 1.0 | [pendiente] | [pendiente] | Primera versión aprobada por el equipo y el profesor. |

---

# 1. Introducción

## 1.1 Propósito del documento

Este documento describe de forma detallada los requerimientos del **Sistema de Gestión de Cafeterías con Encuestas QR** (en adelante, el *Sistema*) para la Escuela Nacional de Estudios Superiores, Unidad Morelia, de la UNAM. Su finalidad es definir, sin ambigüedad, qué debe hacer el Sistema y bajo qué restricciones debe operar, de modo que sirva como referencia común para:

- El equipo de desarrollo, durante el diseño, la implementación y las pruebas.
- El profesor titular del curso *Administración de Proyectos*, como base de evaluación.
- Las autoridades académicas de la ENES Morelia, en su carácter de *stakeholders* y usuarios finales del módulo de reportes.
- Cualquier persona que se incorpore al proyecto en fases posteriores (mantenimiento o ampliación).

## 1.2 Alcance del sistema

El Sistema permitirá a los alumnos de la ENES Morelia registrar, de forma anónima y desde su dispositivo móvil, su nivel de satisfacción respecto al menú servido en cualquiera de las seis (6) cafeterías activas del campus. El registro se realiza al escanear un código **QR** colocado en cada establecimiento, lo cual abre un formulario breve. La información agregada se pone a disposición de las autoridades académicas a través de un panel de reportes, para sustentar decisiones de asignación, renovación o mejora del servicio de cafeterías.

**Cafeterías incluidas en el alcance:** Aithana, Fresno, Azul y Oro, CSAM, Kiosko 1, Kiosko 2.

**Quedan fuera del alcance** de esta versión del Sistema:

- Procesos de pago dentro de las cafeterías.
- Toma o gestión de pedidos.
- Gestión de inventario o de proveedores de las cafeterías.
- Integración con sistemas escolares (SIAE u otros) más allá de la autenticación administrativa.

## 1.3 Definiciones, acrónimos y abreviaturas

| Término | Definición |
|---|---|
| Alumno | Estudiante inscrito en la ENES Morelia que utiliza una cafetería del campus y responde la encuesta de satisfacción de forma anónima. |
| Autoridad | Funcionario académico-administrativo con permiso de lectura sobre reportes consolidados (jefatura de servicios escolares u homólogo). |
| Administrador | Usuario con permisos elevados para gestionar el catálogo de cafeterías, menús y cuentas de autoridad. |
| Cafetería | Cada uno de los seis (6) servicios de comida activos en el campus. |
| Menú del día | Conjunto de platillos ofrecidos por una cafetería en una fecha determinada. |
| QR | *Quick Response code*. Código de matriz bidimensional impreso en la cafetería; al escanearse abre el formulario. |
| Encuesta | Instancia de formulario asociada a un *Menú del día*, identificada por un *survey_id* único. |
| Respuesta | Conjunto de calificaciones y comentario que un Alumno deposita para una Encuesta. |
| SRS | *Software Requirements Specification*. Este documento. |
| API | Interfaz de programación de aplicaciones (en este Sistema, REST sobre HTTPS). |
| PWA | *Progressive Web App*. Aplicación web instalable en dispositivos móviles. |
| JWT | *JSON Web Token*. Mecanismo de sesión para usuarios autenticados. |
| RF | Requerimiento Funcional. |
| RNF | Requerimiento No Funcional. |
| IEEE 830 / 29148 | Estándares de la *IEEE* para especificación de requerimientos de software. |

## 1.4 Referencias

- IEEE Std 29148-2018 — *Systems and Software Engineering — Life cycle processes — Requirements engineering*.
- IEEE Std 830-1998 — *Recommended Practice for Software Requirements Specifications*.
- Material de curso: `PROYECTO_FINAL.md`, `1_temario.md`, `U3_T1.md`, `Técnicas_Requerimientos.md`, `Diagrama de Componentes.md`.

## 1.5 Visión general del documento

La Sección 2 ofrece una visión general del Sistema, sus usuarios y restricciones. La Sección 3 enumera los requerimientos funcionales y la Sección 4 los no funcionales. La Sección 5 contiene los diagramas de casos de uso y de arquitectura. La Sección 6 describe el modelo de datos. La Sección 7 fija los criterios de aceptación. Las secciones 8 y 9 establecen la gestión de cambios y la aprobación formal del documento. Los anexos reproducen la plantilla rápida de requerimientos, el instrumento de la encuesta diagnóstica y la bitácora de observación directa.

---

# 2. Descripción general del sistema

## 2.1 Perspectiva del producto

El Sistema se compone de tres piezas principales que interactúan a través de HTTPS: una **PWA** (Progressive Web App) que se abre al escanear el QR, una **API REST** desarrollada en *FastAPI* que concentra la lógica de negocio, y una base de datos **PostgreSQL** que persiste catálogos, encuestas, respuestas y bitácoras. Las autoridades académicas acceden al mismo backend mediante un panel web autenticado.

```text
    Alumno (movil) --escanea QR--> PWA --> API REST (FastAPI) --> PostgreSQL
                                            ^
                                            |
                                Autoridad / Admin (panel web con JWT)
```

## 2.2 Funciones principales del sistema

- Gestión del catálogo de las seis (6) cafeterías del campus.
- Registro diario del menú servido por cada cafetería.
- Emisión y rotación de códigos QR (uno fijo por cafetería y uno dinámico por menú del día).
- Captura anónima de la respuesta del alumno sobre el menú del día.
- Control de duplicados por dispositivo/sesión.
- Autenticación de autoridades y administradores.
- Tablero y reportes consolidados de satisfacción.
- Exportación de reportes en formato PDF y CSV.
- Alertas configurables por umbral de satisfacción.
- Registro de auditoría de acciones administrativas.

## 2.3 Características de los usuarios

| Tipo de usuario | Descripción | Nivel técnico |
|---|---|---|
| Alumno | Estudiante de la ENES que escanea el QR de la cafetería y responde la encuesta de forma anónima desde su smartphone. | Bajo |
| Autoridad | Personal académico-administrativo autorizado para consultar reportes y descargarlos. | Medio |
| Administrador | Persona encargada de cargar el catálogo de cafeterías, los menús del día y las cuentas de Autoridad. | Medio-Alto |

## 2.4 Restricciones del sistema

- El *backend* se desarrollará en **Python 3.11 o superior** utilizando el framework **FastAPI**.
- La base de datos será **PostgreSQL 15** o superior.
- El *frontend* para el alumno será una **PWA** accesible desde cualquier navegador móvil moderno, sin requerir instalación obligatoria desde tienda.
- Toda comunicación cliente-servidor se realizará por **HTTPS**.
- El código fuente se versionará en un repositorio **Git** alojado en **GitHub**, conforme al punto 6 de `PROYECTO_FINAL.md`.
- El Sistema se entrega como prototipo funcional de despliegue local o en servidor de la ENES; no se contempla despliegue en infraestructura comercial de pago para esta versión.
- La metodología de desarrollo adoptada es **Scrum adaptado** a un equipo de tres integrantes, con *sprints* cortos hasta el 1 de junio de 2026 (fecha de entrega).

## 2.5 Suposiciones y dependencias

- Los alumnos cuentan con *smartphone* con cámara y conexión a datos móviles o a la red Wi-Fi del campus.
- Cada cafetería exhibirá el QR en un lugar visible (mesa, mostrador o cartel cercano).
- Las autoridades académicas autorizan la operación del Sistema y proveerán las credenciales iniciales para los usuarios de tipo Autoridad.
- Existe un responsable, por cafetería, encargado de cargar el menú del día antes del servicio.
- Se asume disponibilidad eléctrica y de red razonable en el campus durante el horario de servicio.

---

# 3. Requerimientos funcionales

Los requerimientos funcionales describen *qué debe hacer* el Sistema. Cada uno se identifica con la nomenclatura **RF-NN** y se presenta con el mismo formato.

## RF-01 — Gestión del catálogo de cafeterías

- **Prioridad:** Alta
- **Descripción:** El Sistema debe permitir al Administrador crear, consultar, actualizar y desactivar registros de cafeterías. Se cargarán inicialmente las seis (6) cafeterías del campus: Aithana, Fresno, Azul y Oro, CSAM, Kiosko 1 y Kiosko 2.
- **Actor:** Administrador
- **Entradas:** Nombre, ubicación, estado (activa/inactiva).
- **Proceso:** Validar nombre único; persistir en la tabla `Cafeteria`; registrar acción en auditoría.
- **Salidas:** Cafetería registrada; listado actualizado.

## RF-02 — Registro del menú del día

- **Prioridad:** Alta
- **Descripción:** El Sistema debe permitir registrar, para cada cafetería y fecha, la descripción del menú ofrecido.
- **Actor:** Administrador o responsable de cafetería autenticado
- **Entradas:** Identificador de cafetería, fecha, descripción del menú.
- **Proceso:** Validar que no exista un menú duplicado para la misma cafetería y fecha; persistir en la tabla `Menu`; emitir automáticamente una Encuesta asociada.
- **Salidas:** Menú del día registrado y Encuesta lista para recibir respuestas.

## RF-03 — Generación de códigos QR

- **Prioridad:** Alta
- **Descripción:** El Sistema debe generar dos clases de códigos QR: (a) uno permanente por cafetería, que redirige al menú del día vigente; y (b) uno dinámico por Encuesta, codificando un *survey_id* único.
- **Actor:** Sistema (automático), supervisado por el Administrador
- **Entradas:** Identificador de cafetería o de menú.
- **Proceso:** Generar token; construir URL pública con el token; renderizar imagen QR descargable.
- **Salidas:** Imagen QR en formato PNG o SVG lista para imprimir.

## RF-04 — Acceso anónimo al formulario de satisfacción

- **Prioridad:** Alta
- **Descripción:** Al escanear el QR, el Sistema debe abrir el formulario de la Encuesta activa correspondiente, sin requerir registro ni inicio de sesión por parte del alumno.
- **Actor:** Alumno
- **Entradas:** URL embebida en el QR (*survey_id*).
- **Proceso:** Validar que la Encuesta exista y esté activa; cargar el formulario en menos de 2 segundos.
- **Salidas:** Formulario renderizado en el dispositivo del alumno.

## RF-05 — Captura de la respuesta de satisfacción

- **Prioridad:** Alta
- **Descripción:** El Sistema debe registrar la calificación del alumno sobre el menú del día, en cuatro dimensiones evaluadas en escala de 1 a 5, más un comentario libre opcional.
- **Actor:** Alumno
- **Entradas:** Sabor (1-5), porción (1-5), higiene (1-5), atención (1-5), comentario libre (texto, máx. 280 caracteres).
- **Proceso:** Validar rangos; calcular promedio simple; persistir en la tabla `Respuesta` con *timestamp* y *device_hash*.
- **Salidas:** Mensaje de agradecimiento al alumno; respuesta almacenada.

## RF-06 — Prevención de respuestas duplicadas

- **Prioridad:** Media
- **Descripción:** El Sistema debe impedir que un mismo dispositivo responda más de una vez a la misma Encuesta dentro de una ventana mínima de una (1) hora.
- **Actor:** Sistema (automático)
- **Entradas:** Cookie de sesión y/o hash de identificadores del dispositivo (*device_hash*).
- **Proceso:** Comparar contra respuestas previas a la misma Encuesta; rechazar con mensaje claro si se detecta duplicidad.
- **Salidas:** Respuesta aceptada o mensaje de rechazo no intrusivo.

## RF-07 — Autenticación de autoridades y administradores

- **Prioridad:** Alta
- **Descripción:** El Sistema debe permitir el inicio de sesión de Autoridades y Administradores mediante correo y contraseña, emitiendo un token JWT con expiración configurable (por defecto, 8 horas).
- **Actor:** Autoridad, Administrador
- **Entradas:** Correo electrónico, contraseña.
- **Proceso:** Verificar credenciales contra la tabla `Usuario` (*password_hash* con `bcrypt`); emitir JWT firmado.
- **Salidas:** Token de sesión y acceso al panel correspondiente al rol.

## RF-08 — Tablero de resultados

- **Prioridad:** Alta
- **Descripción:** El Sistema debe ofrecer a las Autoridades un tablero con resultados de satisfacción por cafetería, por fecha y por dimensión evaluada.
- **Actor:** Autoridad
- **Entradas:** Rango de fechas, cafetería(s) seleccionada(s), dimensión.
- **Proceso:** Agregar respuestas (promedio, conteo, tendencias); renderizar gráficas y tablas.
- **Salidas:** Visualización web con métricas y gráficas.

## RF-09 — Exportación de reportes

- **Prioridad:** Media
- **Descripción:** El Sistema debe permitir descargar reportes consolidados en formatos PDF y CSV.
- **Actor:** Autoridad
- **Entradas:** Mismos filtros del tablero (RF-08).
- **Proceso:** Renderizar plantilla de reporte; generar archivo PDF y archivo CSV; registrar la descarga en auditoría.
- **Salidas:** Archivo PDF y/o CSV con los resultados del rango solicitado.

## RF-10 — Alertas por bajo nivel de satisfacción

- **Prioridad:** Media
- **Descripción:** El Sistema debe notificar (en el panel y, opcionalmente, por correo) cuando el promedio de satisfacción de una cafetería caiga por debajo de un umbral configurable, calculado sobre una ventana móvil de *N* días.
- **Actor:** Sistema (automático), Autoridad
- **Entradas:** Umbral (1-5), ventana de tiempo (días).
- **Proceso:** Recalcular promedios al cierre del día; comparar contra el umbral; emitir alerta si procede.
- **Salidas:** Notificación visible en el panel; correo opcional.

## RF-11 — Registro de auditoría

- **Prioridad:** Media
- **Descripción:** El Sistema debe registrar las acciones administrativas sensibles (alta/baja/edición de cafeterías, menús y usuarios; descarga de reportes) con marca de tiempo y autor.
- **Actor:** Sistema (automático)
- **Entradas:** Identificador del usuario autenticado, acción ejecutada, recurso afectado.
- **Proceso:** Insertar fila en la tabla `Auditoria`.
- **Salidas:** Bitácora consultable por el Administrador.

---

# 4. Requerimientos no funcionales

## 4.1 Rendimiento

- **RNF-01.** El 95 % de las peticiones al formulario de satisfacción debe resolverse en menos de **2 segundos** con la red del campus en condiciones normales.
- **RNF-02.** El Sistema debe soportar al menos **500 respuestas concurrentes** durante la hora pico (típicamente entre 13:30 y 15:00).

## 4.2 Seguridad

- **RNF-03.** Toda comunicación cliente-servidor debe realizarse por **HTTPS**.
- **RNF-04.** Las contraseñas de Autoridades y Administradores deben almacenarse como *hash* usando `bcrypt` (con *cost factor* ≥ 12).
- **RNF-05.** Los tokens JWT deben firmarse con un secreto rotado al menos cada semestre y expirar en un plazo máximo de 8 horas.
- **RNF-06.** Todas las acciones administrativas sensibles deben quedar registradas en la bitácora de auditoría (RF-11).

## 4.3 Usabilidad

- **RNF-07.** La PWA debe ser *mobile-first* y el formulario debe poder completarse en **menos de 30 segundos** sin necesidad de *scroll* innecesario en pantallas ≥ 5".
- **RNF-08.** Los textos del formulario deben estar en español, con lenguaje claro y libre de tecnicismos.

## 4.4 Disponibilidad

- **RNF-09.** El Sistema debe presentar una disponibilidad mínima del **99 %** en horario académico hábil (07:00-22:00, lunes a viernes).

## 4.5 Mantenibilidad

- **RNF-10.** El código fuente debe respetar las guías de estilo `PEP 8` para Python y disponer de *type hints* en las firmas públicas.
- **RNF-11.** La API debe exponer su documentación interactiva automáticamente mediante el generador integrado de FastAPI (`/docs`, OpenAPI 3).

## 4.6 Privacidad y protección de datos

- **RNF-12.** La respuesta del alumno se recolecta de forma **anónima**; no se solicita identificación personal.
- **RNF-13.** El *device_hash* usado para el control de duplicados se calcula como *hash* salado y no es reversible a identificadores del dispositivo.

---

# 5. Diagramas del sistema

## 5.1 Diagrama de casos de uso

![Diagrama de Casos de Uso](diagramas/04-casos-uso.png)

Actores: Alumno (acceso anónimo), Autoridad (consulta y descarga reportes), Administrador (gestión del catálogo, menús, QR y usuarios). Las relaciones punteadas marcadas `include` denotan dependencia obligatoria con *Iniciar sesión* o con *Generar QR*.

## 5.2 Diagrama de componentes

![Diagrama de Componentes](diagramas/02-componentes.png)

El sistema se organiza en tres capas físicas (Cliente, Servidor de aplicación, Datos). La API REST de FastAPI orquesta los módulos internos (Auth, QR, Reportes, Auditoría) y es el único punto de entrada a PostgreSQL.

## 5.3 Diagrama de clases

![Diagrama de Clases](diagramas/03-clases.png)

Modelo de dominio con seis clases principales y la enumeración `Rol`. Las cardinalidades expresan las relaciones declaradas en la Sección 6.

---

# 6. Modelo de datos

![Diagrama Entidad-Relación](diagramas/01-er.png)

A continuación se listan las entidades principales con sus atributos clave.

| Entidad | Atributos principales |
|---|---|
| `Cafeteria` | `id` (PK), `nombre`, `ubicacion`, `activo`. |
| `Menu` | `id` (PK), `cafeteria_id` (FK), `fecha`, `descripcion`. |
| `Encuesta` | `id` (PK), `menu_id` (FK), `fecha_emision`, `qr_token` (único), `activo`. |
| `Respuesta` | `id` (PK), `encuesta_id` (FK), `sabor` (1-5), `porcion` (1-5), `higiene` (1-5), `atencion` (1-5), `comentario`, `timestamp`, `device_hash`. |
| `Usuario` | `id` (PK), `nombre`, `email` (único), `password_hash`, `rol` (*autoridad*/*administrador*). |
| `Auditoria` | `id` (PK), `usuario_id` (FK), `accion`, `recurso`, `timestamp`. |

**Relaciones:** una `Cafeteria` tiene muchos `Menu`; cada `Menu` origina una `Encuesta` activa por defecto; una `Encuesta` recibe muchas `Respuesta`; cada acción administrativa de un `Usuario` se registra como `Auditoria`.

---

# 7. Criterios de aceptación

| Requerimiento | Criterio observable |
|---|---|
| RF-01 | El Administrador da de alta las 6 cafeterías del campus y aparecen listadas correctamente; un nombre repetido es rechazado. |
| RF-02 | Al cargar un menú para una cafetería en una fecha, queda registrado y se crea automáticamente una Encuesta activa. |
| RF-03 | Al solicitar el QR de una cafetería o de una encuesta, se descarga una imagen QR escaneable que abre la URL esperada. |
| RF-04 | Un alumno con un teléfono estándar escanea el QR y el formulario carga en menos de 2 segundos sin requerir login. |
| RF-05 | Una respuesta válida queda persistida en la tabla `Respuesta` y el alumno recibe el mensaje de agradecimiento. |
| RF-06 | Un segundo intento de respuesta desde el mismo dispositivo dentro de una hora es rechazado con un mensaje claro. |
| RF-07 | Una autoridad inicia sesión con credenciales válidas y obtiene un JWT; con credenciales inválidas el acceso es denegado. |
| RF-08 | El tablero muestra promedios y conteos por cafetería para el rango seleccionado, con respuesta de la consulta ≤ 2 s. |
| RF-09 | La descarga genera un PDF y/o CSV con los mismos datos vistos en el tablero, y queda registrada en auditoría. |
| RF-10 | Al situar el umbral por encima del promedio actual de una cafetería, se dispara la alerta en el panel. |
| RF-11 | Cada acción administrativa sensible aparece en la bitácora con autor, recurso y *timestamp*. |

---

# 8. Gestión de cambios

Cualquier modificación posterior a este documento se registrará en la siguiente tabla y deberá ser aprobada por el equipo de desarrollo y comunicada al profesor del curso.

| Fecha | Sección afectada | Cambio | Autor | Aprobado por |
|---|---|---|---|---|
|   |   |   |   |   |
|   |   |   |   |   |
|   |   |   |   |   |

---

# 9. Aprobación del documento

| Nombre | Rol | Firma | Fecha |
|---|---|---|---|
| Mijangos Pimienta, Pablo Adolfo | Integrante |   |   |
| Ortega Mendoza, Roman Yair | Integrante / Líder del proyecto |   |   |
| Humberto [Apellido Apellido] | Integrante |   |   |
| [Nombre del profesor] | Profesor del curso |   |   |

---

# Anexo A — Plantilla rápida de requerimiento

- **ID:**
- **Nombre:**
- **Descripción:**
- **Actor:**
- **Entradas:**
- **Proceso:**
- **Salidas:**
- **Prioridad:** Alta / Media / Baja

---

# Anexo B — Instrumento de la encuesta diagnóstica

Como técnica de levantamiento de requerimientos se aplicó una **encuesta diagnóstica previa** a una muestra de estudiantes de la ENES Morelia, con el propósito de sustentar la problemática y dimensionar el comportamiento actual. El cuestionario se conformó por los siguientes ítems:

1. ¿En cuáles de las cafeterías del campus consumes con mayor frecuencia? (selección múltiple: Aithana, Fresno, Azul y Oro, CSAM, Kiosko 1, Kiosko 2).
2. ¿Con qué frecuencia consumes en cafeterías del campus? (Diaria / 3-4 veces por semana / 1-2 veces por semana / ocasional).
3. ¿Cómo calificas en general el sabor del menú? (Escala 1-5).
4. ¿Cómo calificas en general la porción servida? (Escala 1-5).
5. ¿Cómo calificas la higiene del servicio? (Escala 1-5).
6. ¿Cómo calificas la atención al usuario? (Escala 1-5).
7. ¿Has reportado alguna vez una queja o sugerencia sobre el servicio? (Sí / No).
8. Si respondiste Sí, ¿obtuviste respuesta? (Sí / No / Parcialmente).
9. ¿Estarías dispuesto a calificar el menú diario escaneando un código QR? (Sí / No / Tal vez).
10. Comentarios libres (texto abierto).

Los resultados de esta encuesta se reportarán como anexo gráfico en la versión 1.0 del documento.

---

# Anexo C — Bitácora de observación directa

Como segunda técnica de elicitación se realizaron sesiones de **observación directa** en las cafeterías del campus, en horarios de mayor afluencia (12:30-15:30). La siguiente tabla resume las observaciones; el detalle se incorporará en la versión 1.0.

| Fecha | Cafetería | Horario | Observador | Hallazgos clave |
|---|---|---|---|---|
|   | Aithana    |   |   |   |
|   | Fresno     |   |   |   |
|   | Azul y Oro |   |   |   |
|   | CSAM       |   |   |   |
|   | Kiosko 1   |   |   |   |
|   | Kiosko 2   |   |   |   |

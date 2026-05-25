## Modelo Incremental

### Descripción

El sistema se construye y entrega en partes funcionales (incrementos).
Cada incremento pasa por todas las fases del ciclo.

### Características

-   Entregas parciales funcionales
-   Retroalimentación continua
-   Mayor flexibilidad

### Ventajas

-   Valor temprano para el cliente
-   Permite ajustes progresivos

### Desventajas

-   Requiere buena planificación de arquitectura
-   Puede generar deuda técnica si no se controla


## Etapas del Modelo Incremental

## 1. Planificación General

### Objetivo

Definir la visión completa del sistema y dividirlo en incrementos.

### Actividades

-   Definir alcance general
-   Identificar módulos principales
-   Priorizar funcionalidades
-   Planificar número de incrementos

### Entregable

Plan de desarrollo incremental.

------------------------------------------------------------------------

## 2. Análisis de Requisitos del Incremento

### Objetivo

Definir los requisitos específicos del incremento actual.

### Actividades

-   Refinar funcionalidades del incremento
-   Validar con el cliente
-   Ajustar prioridades

### Entregable

Documento de requisitos del incremento.

------------------------------------------------------------------------

## 3. Diseño del Incremento

### Objetivo

Diseñar la parte del sistema correspondiente al incremento.

### Actividades

-   Diseño técnico del módulo
-   Ajustes de arquitectura si es necesario
-   Diseño de base de datos relacionado

### Entregable

Documento de diseño del incremento.

------------------------------------------------------------------------

## 4. Desarrollo (Implementación)

### Objetivo

Construir la funcionalidad del incremento.

### Actividades

-   Programación
-   Integración con incrementos anteriores
-   Pruebas unitarias

### Entregable

Funcionalidad operativa integrada al sistema.

------------------------------------------------------------------------

## 5. Pruebas del Incremento

### Objetivo

Validar que el incremento funcione correctamente.

### Actividades

-   Pruebas unitarias
-   Pruebas de integración
-   Validación con el cliente

### Entregable

Incremento aprobado.

------------------------------------------------------------------------

## 6. Entrega Parcial

El incremento se libera para uso parcial del sistema. El ciclo se repite
hasta completar el sistema.

------------------------------------------------------------------------

# Caso Práctico: Sistema de Control de Biblioteca Universitaria

## Aplicando el Modelo Incremental

------------------------------------------------------------------------

# Planificación General

El sistema se divide en cuatro incrementos:

1.  Gestión de usuarios
2.  Gestión de libros
3.  Gestión de alumnos
4.  Préstamos y reportes

------------------------------------------------------------------------

# Incremento 1: Gestión de Usuarios

## Objetivo

Permitir acceso seguro al sistema.

### Análisis

-   Definir roles: administrador y bibliotecario
-   Definir reglas de autenticación

### Diseño

Tabla Usuarios: - id_usuario - nombre - correo - contraseña - rol

### Desarrollo

-   Implementación de login
-   Control de acceso por roles

### Pruebas

-   Validar autenticación
-   Verificar manejo de errores

### Entrega

Sistema con acceso controlado.

------------------------------------------------------------------------

# Incremento 2: Gestión de Libros

## Objetivo

Permitir registrar y consultar libros.

### Análisis

-   Definir campos
-   Validar ISBN único

### Diseño

Tabla Libros: - id_libro - titulo - autor - isbn - categoria -
disponible

### Desarrollo

-   CRUD completo

### Pruebas

-   Validar creación y edición
-   Verificar duplicados

### Entrega

Sistema con gestión de libros funcional.

------------------------------------------------------------------------

# Incremento 3: Gestión de Alumnos

## Objetivo

Registrar alumnos que solicitarán préstamos.

### Análisis

-   Datos necesarios
-   Validar matrícula única

### Diseño

Tabla Alumnos: - id_alumno - nombre - matricula - carrera

### Desarrollo

-   CRUD de alumnos

### Pruebas

-   Validar registros
-   Verificar duplicados

### Entrega

Sistema con gestión de alumnos funcional.

------------------------------------------------------------------------

# Incremento 4: Préstamos y Reportes

## Objetivo

Completar la funcionalidad principal.

### Análisis

-   Validar disponibilidad de libros
-   Definir reglas de préstamo

### Diseño

Tabla Prestamos: - id_prestamo - id_libro - id_alumno - fecha_prestamo -
fecha_devolucion

### Desarrollo

-   Registro de préstamos
-   Registro de devoluciones
-   Generación de reportes

### Pruebas

-   Validar reglas de negocio
-   Verificar reportes

### Entrega Final

Sistema completo y funcional.

------------------------------------------------------------------------


### Diagrama

``` mermaid
flowchart LR
    A[Incremento 1] --> B[Incremento 2]
    B --> C[Incremento 3]
    C --> D[Incremento ...]
    D --> E[Incremento N]
    E --> F[Sistema Completo]
```





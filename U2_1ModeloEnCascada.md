# UNIDAD 2. 
# Modelos del Ciclo de Vida del Desarrollo de Software

## Modelo en Cascada (Waterfall)

### Descripción

Es un modelo secuencial donde cada fase debe completarse antes de iniciar la siguiente. Es uno de los modelos más tradicionales y
estructurados. La versión original fue propuesta por *Winston W. Royce en 1970* y posteriormente revisada por *Barry Boehm en 1980* e *Ian Sommerville en 1985*.

### Características

-   Documentación extensa
-   Fases claramente definidas
-   Poco flexible ante cambios
-   Adecuado cuando los requisitos están bien definidos

### Ventajas

-   Fácil de entender y gestionar
-   Buena trazabilidad
-   Control claro del proyecto

### Desventajas

-   Difícil adaptación a cambios
-   Retroalimentación tardía del cliente

# Etapas del Modelo en Cascada

## 1. Recolección y Análisis de Requisitos

### Objetivo

**Definir claramente qué debe hacer el sistema.**

### Actividades

-   Entrevistas con el cliente
-   Identificación de requisitos funcionales
-   Identificación de requisitos no funcionales
-   Documentación formal

### Entregable

> Documento de Especificación de Requisitos aprobado.

------------------------------------------------------------------------

## 2. Diseño del Sistema

### Objetivo

**Definir cómo se construirá el sistema.**

### Incluye

-   Arquitectura general
-   Diseño de base de datos
-   Diagramas de componentes
-   Diseño detallado

### Entregable

> Documento de Diseño Técnico.

------------------------------------------------------------------------

## 3. Implementación (Codificación)

### Objetivo

**Convertir el diseño en código funcional.**

### Actividades

-   Desarrollo por módulos
-   Uso de estándares de codificación
-   Pruebas unitarias

### Entregable

> Sistema funcional desarrollado.

------------------------------------------------------------------------

## 4. Integración y Pruebas

### Objetivo

**Verificar que el sistema cumple los requisitos.**

### Incluye

-   Pruebas unitarias
-   Pruebas de integración
-   Pruebas de sistema
-   Pruebas de aceptación

### Entregable

> Sistema validado y reporte de pruebas.

------------------------------------------------------------------------

## 5. Implementación (Despliegue)

### Objetivo

**Instalar el sistema en el entorno real.**

### Actividades

-   Instalación
-   Configuración
-   Capacitación

### Entregable

> Sistema en producción.

------------------------------------------------------------------------

## 6. Mantenimiento

### Objetivo

**Corregir errores y realizar mejoras.**

### Tipos

-   Correctivo
-   Adaptativo
-   Perfectivo
-   Preventivo

### Diagrama

``` mermaid
flowchart TD
    A[Recolección y Análisis de requisitos] --> B[Diseño del Sistema]
    B --> C[Implementación]
    C --> D[Pruebas]
    D --> E[Despliegue]
    E --> F[Mantenimiento]
```


## Caso Práctico: Sistema de Control de Biblioteca Universitaria

### Contexto

La universidad necesita un sistema web para: - Registrar libros -
Registrar alumnos - Gestionar préstamos - Registrar devoluciones -
Generar reportes

------------------------------------------------------------------------

## Aplicación del Modelo en Cascada

### Etapa 1: Requisitos

### Problema Actual

Control manual en hojas de cálculo.

### Requisitos Funcionales

-   Registrar libros
-   Registrar alumnos
-   Registrar préstamos
-   Registrar devoluciones
-   Generar reportes

### Requisitos No Funcionales

-   Sistema web
-   Base de datos
-   Autenticación
-   Tiempo de respuesta menor a 3 segundos

------------------------------------------------------------------------

## Etapa 2: Diseño

### Arquitectura

Modelo de 3 capas: - Presentación - Lógica de negocio - Datos

### Base de Datos

**Libros** - id_libro - titulo - autor - isbn - categoria - disponible

**Alumnos** - id_alumno - nombre - matricula - carrera

**Prestamos** - id_prestamo - id_libro - id_alumno - fecha_prestamo -
fecha_devolucion

------------------------------------------------------------------------

## Etapa 3: Implementación

Módulos desarrollados: - Gestión de libros - Gestión de alumnos -
Registro de préstamos - Reportes

------------------------------------------------------------------------

## Etapa 4: Pruebas

-   Validación de préstamos
-   Verificación de disponibilidad
-   Corrección de errores detectados

------------------------------------------------------------------------

## Etapa 5: Despliegue

-   Instalación en servidor institucional
-   Configuración de base de datos
-   Capacitación al personal

------------------------------------------------------------------------

## Etapa 6: Mantenimiento

Mejoras posteriores: - Multas por retraso - Exportación a Excel -
Optimización de consultas

------------------------------------------------------------------------

# Reflexión Final

El Modelo en Cascada proporciona: - Orden - Documentación clara -
Control del proyecto

Sin embargo: - Los cambios tardíos son costosos. - El cliente ve
resultados hasta fases avanzadas.




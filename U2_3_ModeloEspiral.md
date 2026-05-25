## Modelo Espiral

### Descripción

El Modelo Espiral es un modelo de desarrollo de software orientado a la
gestión de riesgos. Fue propuesto por Barry Boehm en 1986 y combina
características del modelo en cascada, el desarrollo incremental y el
prototipado.

Su principal característica es que cada ciclo del proyecto se analiza
desde la perspectiva del riesgo, permitiendo reducir la incertidumbre
progresivamente.

---

### Características

-   Orientado a riesgos
-   Iterativo
-   Alta interacción con el cliente

### Ventajas

-   Ideal para proyectos grandes y complejos
-   Control constante de riesgos

### Desventajas

-   Costoso
-   Requiere experiencia en análisis de riesgos

# 2. Estructura General del Modelo Espiral

Cada iteración (vuelta de la espiral) se divide en cuatro etapas
fundamentales:

1.  Determinación de Objetivos
2.  Análisis y Evaluación de Riesgos
3.  Desarrollo y Verificación
4.  Planificación de la Siguiente Iteración
    1. **Angular**: Indica el avance del proyecto del software dentro de un ciclo.
    2. **Radial**: Indica el aumento del coste del proyecto, ya que con cada nueva iteración se pasa más tiempo desarrollando.

<img src="./img/ModeloEspiral.svg" alt="transistor" width="50%" height="50%">

------------------------------------------------------------------------

# Etapas del Modelo Espiral

## Determinación de Objetivos

En esta fase se establecen los objetivos específicos de la iteración
actual.

### Actividades:

-   Definición de requisitos funcionales y no funcionales.
-   Identificación de restricciones técnicas y económicas.
-   Evaluación de alternativas de solución.

### Productos Generados:

-   Documento de objetivos de iteración.
-   Lista preliminar de requisitos.
-   Criterios de aceptación.

------------------------------------------------------------------------

##  Análisis y Evaluación de Riesgos

Es la fase central del modelo.

### Actividades:

-   Identificación de riesgos técnicos.
-   Identificación de riesgos operativos.
-   Identificación de riesgos financieros.
-   Desarrollo de prototipos o pruebas de concepto.
-   Evaluación de impacto y probabilidad.

### Productos Generados:

-   Matriz de riesgos.
-   Estrategias de mitigación.
-   Prototipos validados.

------------------------------------------------------------------------

##  Desarrollo y Verificación

Se construye el incremento del sistema.

### Actividades:

-   Diseño arquitectónico.
-   Diseño detallado.
-   Codificación.
-   Pruebas unitarias.
-   Pruebas de integración.
-   Validación con el cliente.

### Productos Generados:

-   Incremento funcional del sistema.
-   Resultados de pruebas.
-   Documentación técnica actualizada.

------------------------------------------------------------------------

## Planificación de la Siguiente Iteración

Se evalúan resultados y se planifica el siguiente ciclo.

### Actividades:

-   Revisión de cumplimiento de objetivos.
-   Reevaluación de riesgos.
-   Ajuste de presupuesto y cronograma.
-   Definición de nuevos objetivos.

### Productos Generados:

-   Plan de siguiente iteración.
-   Estimaciones actualizadas.


# 5. Ejemplo Aplicado: Sistema de Inscripciones Universitario

## 5.1 Contexto del Proyecto

Una universidad requiere desarrollar un sistema web que permita:

-   Registro de alumnos
-   Inscripción a materias
-   Validación automática de prerrequisitos
-   Pago en línea
-   Generación de horarios

Debido a la complejidad técnica y operativa, se decide utilizar el
Modelo Espiral.

------------------------------------------------------------------------

# 6. Aplicación por Iteraciones

## Iteración 1 -- Registro Básico

### Objetivos

-   Implementar registro de alumnos.
-   Definir arquitectura base.

### Riesgos Identificados

-   Integración con sistema existente.
-   Seguridad de datos personales.

### Resultado

-   Módulo de registro funcional.
-   Arquitectura validada.

------------------------------------------------------------------------

## Iteración 2 -- Inscripción y Reglas Académicas

### Objetivos

-   Permitir inscripción a materias.
-   Validar prerrequisitos automáticamente.

### Riesgos Identificados

-   Complejidad de reglas académicas.
-   Inconsistencias en historiales.

### Resultado

-   Sistema de inscripción funcional con validación.

------------------------------------------------------------------------

## Iteración 3 -- Pagos en Línea

### Objetivos

-   Integrar pasarela de pago.
-   Generar comprobantes digitales.

### Riesgos Identificados

-   Fallos en transacciones.
-   Vulnerabilidades de seguridad.

### Resultado

-   Sistema de pago seguro y funcional.

------------------------------------------------------------------------

## Iteración 4 -- Optimización y Despliegue

### Objetivos

-   Realizar pruebas de carga.
-   Optimizar rendimiento.

### Riesgos Identificados

-   Saturación del servidor.
-   Problemas de concurrencia.

### Resultado

-   Sistema estable listo para producción.

------------------------------------------------------------------------

# 7. Conclusiones Académicas

El Modelo Espiral es especialmente recomendable cuando:

-   Existen altos niveles de incertidumbre.
-   El proyecto es crítico para la organización.
-   Se manejan nuevas tecnologías.
-   Los requisitos no están completamente definidos.

Permite combinar control, flexibilidad y gestión sistemática de riesgos,
lo que lo convierte en uno de los modelos más robustos para proyectos
complejos.


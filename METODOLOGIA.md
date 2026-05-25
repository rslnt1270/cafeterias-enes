---
title: "Metodología de Desarrollo: Modelo en Cascada"
subtitle: "Sistema de Gestión de Cafeterías con Encuestas QR — ENES Morelia, UNAM"
author:
  - Mijangos Pimienta, Pablo Adolfo
  - Ortega Mendoza, Roman Yair (316197595)
  - Humberto [Apellido]
date: "24 de mayo de 2026"
lang: es
documentclass: article
fontsize: 11pt
geometry: margin=2.3cm
toc: false
---

**Curso:** Administración de Proyectos
**Profesor:** [Nombre del profesor]
**Versión:** 0.1

---

# 1. Elección de la metodología

Para el desarrollo del Sistema se adopta el **Modelo en Cascada** (Royce, 1970; revisado por Boehm 1980 y Sommerville 1985), por las siguientes razones:

- Los requerimientos del Sistema están **bien definidos** desde el inicio (ver `SRS.pdf`) y no se anticipan cambios mayores en las 5 semanas hasta la entrega.
- El curso evalúa cada **fase como un entregable secuencial**: requerimientos → diseño → implementación → control de versiones → entrega. La estructura del modelo coincide con el calendario académico.
- El equipo es **pequeño (3 integrantes)** y el alcance es académico y acotado: no se justifica el *overhead* de metodologías iterativas (sprints, retrospectivas, refinamientos) propias de Scrum o Espiral.
- Facilita la **trazabilidad** de cada decisión y su **documentación clara**, criterios explícitos del curso.

# 2. Etapas del modelo aplicadas al proyecto

| # | Etapa | Actividades realizadas | Entregable |
|---|---|---|---|
| 1 | Recolección y análisis de requisitos | Observación directa en las 6 cafeterías; encuesta diagnóstica a alumnos; identificación de RF y RNF. | `SRS.pdf` (IEEE 830/29148). |
| 2 | Diseño del sistema | Arquitectura PWA + API + BD; modelo ER; diagramas de componentes, clases y casos de uso. | Archivos en `diagramas/` y secciones 5-6 de `SRS.pdf`. |
| 3 | Implementación (codificación) | Desarrollo de la API REST en Python + FastAPI con persistencia PostgreSQL; PWA mínima. | Repositorio GitHub con código fuente. |
| 4 | Integración y pruebas | *Opcional según `PROYECTO_FINAL.md` (punto 7).* Pendiente; cubriría pruebas unitarias y de integración básicas. | No aplica en esta entrega. |
| 5 | Despliegue | Publicación local del backend; entrega del repositorio y de la API documentada vía `/docs` (OpenAPI). | API funcional y documentación final. |
| 6 | Mantenimiento | Fuera del alcance del curso; se enlistan mejoras para futuros equipos. | Sección breve en la entrega final. |

# 3. Cronograma

| # | Etapa | Fechas | Notas |
|---|---|---|---|
| 1 | Requisitos | 24-26 may 2026 | SRS aprobado por el equipo. |
| 2 | Diseño | 26-28 may 2026 | Diagramas y modelo de datos. |
| 3 | Implementación | 28-31 may 2026 | API FastAPI funcional. |
| 4 | Pruebas (opcional) | 31 may 2026 | Si el tiempo lo permite. |
| 5 | Despliegue/entrega | 1 jun 2026 | Antes de las 23:59:59. |

# 4. Roles y responsabilidades

| Integrante | Responsabilidades principales |
|---|---|
| Mijangos Pimienta, Pablo Adolfo | Implementación de la API (rutas, validación, autenticación). |
| Ortega Mendoza, Roman Yair | Coordinación del proyecto, documentación (SRS y metodología), gestión del repositorio. |
| Humberto [Apellido] | Modelado de datos y diagramas UML; carga inicial del catálogo de cafeterías. |

Las tres ramas de trabajo en GitHub (`dev/pablo`, `dev/yair`, `dev/humberto`) reflejan esta división; los cambios se integran a `main` mediante *Pull Requests*.

# 5. Conclusión

El Modelo en Cascada ofrece para este proyecto académico el balance adecuado entre **estructura** (cada fase con su entregable bien definido), **trazabilidad** (de requerimiento → diseño → código) y **simplicidad de gestión** para un equipo pequeño con un plazo corto y fijo. Sus desventajas habituales (rigidez ante cambios y retroalimentación tardía del cliente) son aquí tolerables, porque los requisitos están cerrados desde el SRS y el "cliente" es el profesor del curso, quien evalúa al final.

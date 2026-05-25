# Modelo Ágil de Desarrollo de Software

## Introducción

El modelo ágil de desarrollo de software es un enfoque iterativo e
incremental que promueve la colaboración continua con el cliente, la
adaptación al cambio y la entrega frecuente de software funcional.

Se basa en los principios del Manifiesto Ágil (2001), el cual prioriza:

-   Individuos e interacciones sobre procesos y herramientas.
-   Software funcionando sobre documentación extensiva.
-   Colaboración con el cliente sobre negociación contractual.
-   Respuesta ante el cambio sobre seguir un plan.

------------------------------------------------------------------------

## 1. Conceptualización (Visión del Producto)

En esta etapa se define:

-   La visión general del producto.
-   El problema que se desea resolver.
-   Los objetivos de negocio.
-   El alcance inicial.

**Resultado:** Definición clara del propósito del sistema.

------------------------------------------------------------------------

## 2. Planificación Inicial (Product Backlog)

-   Se crea una lista priorizada de funcionalidades.
-   Las funcionalidades se describen como historias de usuario.
-   Se estiman tiempos y esfuerzo.

**Resultado:** Backlog priorizado y dinámico.

------------------------------------------------------------------------

## 3. Iteración o Sprint

El desarrollo se organiza en ciclos cortos (1 a 4 semanas).

### 3.1 Planificación del Sprint

-   Selección de historias de usuario.
-   Definición del objetivo del sprint.

### 3.2 Desarrollo

-   Programación.
-   Diseño.
-   Integración continua.

### 3.3 Pruebas

-   Pruebas unitarias.
-   Pruebas de integración.
-   Validación funcional.

**Resultado:** Incremento funcional del producto.

------------------------------------------------------------------------

## 4. Revisión (Sprint Review)

-   Presentación del incremento al cliente.
-   Obtención de retroalimentación.
-   Ajuste del backlog.

**Resultado:** Validación del producto y posibles ajustes.

------------------------------------------------------------------------

## 5. Retrospectiva

El equipo analiza:

-   Qué funcionó bien.
-   Qué puede mejorar.
-   Qué acciones implementar en el siguiente sprint.

**Resultado:** Mejora continua del proceso.

------------------------------------------------------------------------

## 6. Liberación (Release)

Después de varias iteraciones:

-   Se entrega una versión estable del producto.
-   Puede ser una entrega parcial o total.
-   Se recopila retroalimentación real del usuario.

------------------------------------------------------------------------

## Características del Modelo Ágil

-   Desarrollo incremental.
-   Entregas frecuentes.
-   Alta adaptabilidad.
-   Participación constante del cliente.
-   Equipos autoorganizados.

------------------------------------------------------------------------

## Ciclo General del Modelo Ágil

Visión → Backlog → Sprint → Incremento → Retroalimentación → Ajuste →
Nuevo Sprint

Este ciclo se repite hasta completar el producto o alcanzar los
objetivos del proyecto.


# Modelo Scrum como Ejemplo de Modelo Ágil

## Introducción

Scrum es uno de los frameworks ágiles más utilizados para la gestión de
proyectos de desarrollo de software. Se basa en ciclos iterativos
llamados *Sprints*, promoviendo la entrega incremental, la colaboración
constante y la mejora continua.

## Historia

Este modelo fue identificado y definido por Ikujiro Nonaka y Hirotaka Takeuchi a principios de los 80, al realizar un análisis de la forma de trabajo de empresas como:  Fuji-Xerox, Canon, Honda, NEC, Epson, Brother, 3M y Hewlett-Packard (Nonaka & Takeuchi, The New New Product Development Game, 1986).

En este análisis,  Nonaka y Takeuchi realizaron una analogía de la forma de trabajo de estas empresas con la formación *scrum* de los jugadores de rugby.

<img src="./img/scrum.jpg" alt="scrum" width="50%" height="50%">

------------------------------------------------------------------------

# Roles en Scrum

## 1. Product Owner

-   Define y prioriza el Product Backlog.
-   Representa al cliente o negocio.
-   Maximiza el valor del producto.

## 2. Scrum Master

-   Facilita el proceso Scrum.
-   Elimina impedimentos.
-   Asegura el cumplimiento del marco de trabajo.

## 3. Equipo de Desarrollo

-   Multidisciplinario y autoorganizado.
-   Construye el incremento del producto.
-   Decide cómo realizar el trabajo.

------------------------------------------------------------------------

# Eventos (Etapas) en Scrum

## 1. Product Backlog

Lista priorizada de requisitos o historias de usuario.

Es un documento de alto nivel para todo el proyecto. Es el conjunto de todos los requisitos de proyecto, el cual contiene descripciones genéricas de funcionalidades deseables, priorizadas según su retorno sobre la inversión (ROI) . 

Este documento permite:
- Realizar estimaciones de esfuerzo
- Proyecciones de horas requeridas por tareas

## 2. Sprint Planning

-   Sprint Backlog: es el subconjunto de requisitos que serán desarrollados durante el siguiente sprint. Al definir el sprint backlog, se describe el cómo el equipo va a implementar los requisitos durante el sprint.
-   Selección de historias para el Sprint.
-   Definición del objetivo del Sprint.

## 3. Sprint (1--4 semanas)

Durante el Sprint se realiza: - Desarrollo - Diseño - Pruebas -
Integración continua

Incluye reuniones diarias llamadas **Daily Scrum**.

## 4. Sprint Review

-   Presentación del incremento.
-   Retroalimentación de stakeholders.

## 5. Sprint Retrospective

-   Evaluación del proceso.
-   Identificación de mejoras.

## 6. Incremento

Producto funcional potencialmente entregable.

------------------------------------------------------------------------

# Diagrama Visual del Flujo Scrum

``` mermaid
flowchart LR
    A[Product Backlog] --> B[Sprint Planning]
    B --> C[Sprint]
    C --> D[Incremento]
    D --> E[Sprint Review]
    E --> F[Sprint Retrospective]
    F --> B
```

El proceso es iterativo: después de la retrospectiva, comienza un nuevo
Sprint.

------------------------------------------------------------------------
## Burn Down Chart
La burn down chart es una gráfica mostrada públicamente que mide la cantidad de requisitos en el Backlog del proyecto pendientes al comienzo de cada Sprint.

<img src="./img/burn.png" alt="burn" width="60%" height="60%">



# Ciclo General de Scrum

Product Backlog → Sprint Planning → Sprint → Incremento → Review →
Retrospective → Nuevo Sprint

------------------------------------------------------------------------

# Ventajas de Scrum

-   Entregas frecuentes.
-   Adaptación al cambio.
-   Mejora continua.
-   Transparencia del proceso.
-   Alta participación del cliente.


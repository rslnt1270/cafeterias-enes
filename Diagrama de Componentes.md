# Diagrama de Componentes en UML

## 1. Introducción

Un **diagrama de componentes** en UML es un diagrama estructural que muestra cómo se organizan y se relacionan los componentes de un sistema a nivel físico o lógico.

Un **componente** es una unidad modular que:
- Encapsula funcionalidad
- Es reutilizable
- Tiene interfaces bien definidas

Ejemplos:
- API REST
- Módulo de autenticación
- Base de datos
- Microservicios

---

## 2. ¿Cuándo se utiliza?

Se utiliza en:

- Diseño de arquitectura de software
- Documentación técnica
- Integración de sistemas
- Reutilización de componentes

Casos ideales:
- Sistemas web
- Microservicios
- Sistemas empresariales

---

## 3. Elementos principales

### 3.1 Componente

Representa una unidad funcional del sistema.

```
+----------------------+
| <<component>>        |
| Servicio de Pagos    |
+----------------------+
```

---

### 3.2 Interfaces

#### Interfaz proporcionada (provided)

Representa lo que el componente ofrece:

```
[Componente] -○
```

#### Interfaz requerida (required)

Representa lo que el componente necesita:

```
[Componente] )-

```

---

### 3.3 Conectores

#### Ensamblaje

```
_________ 
```

#### Dependencia

```
[Frontend] -----> [API]
```

---

### 3.4 Puertos

Puntos de interacción del componente.

---

### 3.5 Artefactos

Archivos físicos como:
- .jar
- .dll
- .exe

---

### 3.6 Paquetes

Agrupan componentes.

---

## 4. Simbología UML

<img src="./img/componentes.png" alt="and" width="50%" height="50%">


---

## 5. Relación con otros diagramas

- Diagrama de clases → diseño lógico
- Diagrama de componentes → arquitectura
- Diagrama de despliegue → infraestructura

---

## 6. Caso práctico 1: Sistema Web

### Enunciado

Sistema de tienda en línea con:
- Frontend
- Backend
- Base de datos
- Servicio de pagos

### Diagrama

```mermaid
flowchart LR
    Frontend --> API
    API --> DB
    API --> Pago

    Frontend[Frontend Web]
    API[API Backend]
    DB[(Base de Datos)]
    Pago[Servicio de Pagos]
```

---

## 7. Caso práctico 2: Microservicios

### Enunciado

Sistema con:
- Servicio de usuarios
- Servicio de pedidos
- Servicio de pagos

### Diagrama

```mermaid
flowchart LR
    Usuario --> Pedido
    Pedido --> Pago

    Usuario[Servicio de Usuarios]
    Pedido[Servicio de Pedidos]
    Pago[Servicio de Pagos]
```

---

## 8. Caso práctico 3: Sistema ERP

### Enunciado

Sistema con:
- Ventas
- Inventario
- Facturación

### Diagrama

```mermaid
flowchart LR
    Ventas --> Inventario
    Ventas --> Facturacion

    Ventas[Módulo de Ventas]
    Inventario[Módulo de Inventario]
    Facturacion[Módulo de Facturación]
```

---

## 9. Buenas prácticas

- Mantener simplicidad
- No mezclar con diagramas de clases
- Nombrar interfaces claramente
- Usar niveles adecuados de abstracción

---

## 10. Errores comunes

- Confundir componentes con clases
- No definir interfaces
- Sobrecargar el diagrama
- Omitir dependencias importantes

---

## 11. Actividad

Dado el sistema:

“Una plataforma educativa con módulos de autenticación, cursos y pagos”

Realiza:
1. Identificación de componentes
2. Definición de interfaces
3. Diagrama de componentes


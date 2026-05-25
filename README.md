# Sistema de Gestión de Cafeterías con Encuestas QR — ENES Morelia, UNAM

Proyecto final del curso **Administración de Proyectos** (Desarrollo de Software). Sistema que captura la satisfacción de los alumnos respecto al menú diario de las 6 cafeterías del campus (Aithana, Fresno, Azul y Oro, CSAM, Kiosko 1, Kiosko 2) mediante códigos QR, y entrega reportes consolidados a las autoridades académicas.

## Equipo

- Mijangos Pimienta, Pablo Adolfo
- Ortega Mendoza, Roman Yair (cuenta: 316197595)
- Humberto [Apellido] (cuenta: pendiente)

## Entregables actuales

| Archivo | Descripción |
|---|---|
| `PROYECTO_FINAL.md` | Definición y criterios del proyecto (entrega: 2026-06-01). |
| `SRS.tex` / `SRS.pdf` | Especificación de Requerimientos (IEEE 830/29148) — versión final para entrega. |
| `SRS.md` / `SRS.docx` | Misma especificación en Markdown/Word para edición colaborativa. |
| `diagramas/` | Fuentes Mermaid (`.mmd`) y PNGs de los diagramas UML: ER, componentes, clases, casos de uso, secuencia, despliegue. |

## Stack del software

Python 3.11 + FastAPI + PostgreSQL 15. PWA mobile-first para el alumno; panel web para autoridades.

## Flujo de trabajo

- Rama `main`: versiones aprobadas.
- Ramas `dev/<nombre>`: trabajo individual de cada integrante; se mergean a `main` vía Pull Request.

## Compilar la documentación

```bash
# PDF (LaTeX)
pdflatex SRS.tex && pdflatex SRS.tex

# DOCX (desde Markdown)
pandoc SRS.md -o SRS.docx --toc --toc-depth=3

# Diagramas (Mermaid)
cd diagramas && mmdc -i 01-er.mmd -o 01-er.png -p puppeteer-config.json -b white --scale 2
```

# API — Sistema de Gestión de Cafeterías ENES Morelia

API REST en **Python 3.11+ / FastAPI / SQLAlchemy** con persistencia en **SQLite** por defecto (cambia `DATABASE_URL` para usar PostgreSQL).

## Cobertura de Requerimientos Funcionales

| RF | Endpoint(s) |
|---|---|
| RF-01 Catálogo cafeterías | `GET/POST/PUT/DELETE /cafeterias/` |
| RF-02 Menú del día | `GET/POST /menus/` (crea Encuesta automáticamente) |
| RF-03 Generación de QR | `GET /encuestas/{id}/qr.png` |
| RF-04 Acceso anónimo al formulario | `GET /r/{qr_token}` |
| RF-05 Captura de respuesta | `POST /encuestas/{qr_token}/respuestas` |
| RF-06 Prevención de duplicados | Lógica interna (ventana de 1 h por `device_hash`) |
| RF-07 Autenticación JWT | `POST /auth/login`, `POST /auth/usuarios`, `GET /auth/me` |
| RF-08 Tablero | `GET /reportes/resumen` |
| RF-09 Exportación CSV | `GET /reportes/resumen.csv` |
| RF-11 Auditoría | Tabla `auditoria` actualizada en cada escritura administrativa |

> RF-10 (alertas por umbral) queda fuera del alcance de este prototipo según el acuerdo de simplicidad.

## Instalación y ejecución

```bash
cd api
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env       # ajusta JWT_SECRET en producción
python -m api.seed         # carga las 6 cafeterías + admin inicial
uvicorn api.main:app --reload
```

Documentación interactiva: <http://localhost:8000/docs>.

## Credenciales iniciales (sólo desarrollo)

| Email | Contraseña | Rol |
|---|---|---|
| `admin@enes.local` | `Admin123!` | administrador |

Cambia la contraseña tras el primer login.

## Flujo típico de prueba

1. `POST /auth/login` con las credenciales de admin → obtiene `access_token`.
2. `POST /menus/` (con `Authorization: Bearer ...`) para registrar el menú del día de una cafetería.
3. `GET /encuestas/{id}/qr.png` para descargar el QR.
4. Escanear el QR → abre `GET /r/{qr_token}` (público) → la PWA muestra el formulario.
5. `POST /encuestas/{qr_token}/respuestas` (público) envía la calificación del alumno.
6. `GET /reportes/resumen?desde=2026-05-24&hasta=2026-06-01` para ver promedios.

## Cambiar a PostgreSQL

En `.env`:

```env
DATABASE_URL=postgresql+psycopg://user:pass@localhost:5432/cafeterias
```

(Requiere instalar `psycopg[binary]`.)

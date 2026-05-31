# Cultura Gamer — versión Flask + PostgreSQL

TP universitario — sitio e-commerce de muestra inspirado en **elit.com.ar**.
**No es un sitio comercial real**: se construyó como ejercicio educativo para la materia *Programación Avanzada*.

Esta es la **versión con backend Python/Flask y base de datos PostgreSQL**.
Es un port de la [versión Java/Spring Boot + MySQL](../cultura-gamer-sql): el **frontend React es el mismo**
y el **contrato de la API REST es idéntico**, así que ambas versiones son intercambiables.

---

## Stack

| Capa     | Tecnología                                       |
|----------|---------------------------------------------------|
| Frontend | React 18 + Vite + React Router + Axios            |
| Backend  | **Python 3 + Flask + SQLAlchemy**                 |
| DB       | **PostgreSQL** (persistente)                      |
| Auth     | JWT (Flask-JWT-Extended) + BCrypt (Flask-Bcrypt)  |
| Build    | pip / venv (back) · npm (front)                   |

### Equivalencias con la versión Java

| Java / Spring Boot              | Python / Flask                          |
|---------------------------------|------------------------------------------|
| Spring Boot                     | Flask (application factory)              |
| JPA / Hibernate                 | SQLAlchemy (Flask-SQLAlchemy)            |
| Entidades `@Entity`             | Modelos `db.Model` (`app/models/`)       |
| `@RestController`               | Blueprints (`app/routes/`)               |
| Spring Security + JWT           | Flask-JWT-Extended (`@jwt_required()`)   |
| BCryptPasswordEncoder           | Flask-Bcrypt                             |
| `data.sql`                      | `app/seed.py`                            |
| `application.properties`        | `app/config.py` + `.env`                 |
| `GlobalExceptionHandler`        | `app/errors.py`                          |

---

## Requisitos previos

- **Python 3.10+** (`python3 --version`)
- **PostgreSQL 13+** corriendo en `localhost:5432`
  - Alternativa rápida con Docker:
    `docker run --name cg-postgres -e POSTGRES_PASSWORD=culturagamer -e POSTGRES_USER=culturagamer -e POSTGRES_DB=culturagamer -p 5432:5432 -d postgres:16`
- **Node 18+** y **npm** (`node -v`, `npm -v`)

> Para el setup paso-a-paso de PostgreSQL (crear usuario y base) y para agregar tus propios
> productos/fotos, mirá [`INSTRUCCIONES.md`](./INSTRUCCIONES.md).

---

## Cómo levantar el proyecto

### 1. Preparar la base de datos (una sola vez)

Con PostgreSQL corriendo, creá el usuario y la base (ver detalle en `INSTRUCCIONES.md`):

```sql
CREATE USER culturagamer WITH PASSWORD 'culturagamer' CREATEDB;
CREATE DATABASE culturagamer OWNER culturagamer;
```

> Si el usuario tiene permiso `CREATEDB`, la app crea la base `culturagamer` sola en el primer
> arranque (equivalente al `createDatabaseIfNotExist=true` de la versión Java).

### 2. Backend (puerto 8080)

```bash
cd backend
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # ajustá credenciales si hace falta
python run.py
```

Al primer arranque:
- SQLAlchemy crea las tablas a partir de los modelos.
- `app/seed.py` carga el catálogo de muestra (29 productos con fotos) si la base está vacía.
- Levanta la API REST en `http://localhost:8080/api`.

> Re-arranques posteriores: las tablas y los datos se mantienen. El seed solo corre si la base
> está vacía. Para empezar de cero: `DROP DATABASE culturagamer;` y rearrancar (ver `INSTRUCCIONES.md`).

### 3. Frontend (puerto 5173)

En otra terminal:

```bash
cd frontend
npm install
npm run dev
```

Abrí `http://localhost:5173`. El proxy de Vite redirige `/api/*` al backend en `localhost:8080`.

---

## Endpoints REST principales

| Método | Endpoint                       | Auth | Descripción                           |
|--------|--------------------------------|------|----------------------------------------|
| POST   | `/api/auth/register`           | No   | Crea un usuario nuevo                  |
| POST   | `/api/auth/login`              | No   | Login → devuelve token JWT             |
| GET    | `/api/productos`               | No   | Lista productos (acepta filtros)       |
| GET    | `/api/productos/{id}`          | No   | Detalle de un producto                 |
| GET    | `/api/categorias`              | No   | Lista todas las categorías             |
| POST   | `/api/ordenes/checkout`        | Sí   | Crea una orden a partir del carrito    |
| GET    | `/api/ordenes/mis-ordenes`     | Sí   | Lista las órdenes del usuario logueado |

Filtros disponibles en `/api/productos`:
`?texto=ryzen&categoriaId=1&precioMin=100000&precioMax=500000`

Los endpoints autenticados requieren el header `Authorization: Bearer <token>`.

---

## Estructura

```
cultura-gamer-flask/
├── backend/
│   ├── requirements.txt          # dependencias Python
│   ├── .env.example              # variables de entorno (copiar a .env)
│   ├── run.py                    # punto de entrada (crea la DB si no existe + arranca)
│   └── app/
│       ├── __init__.py           # create_app() — application factory
│       ├── config.py             # config desde .env (equivale a application.properties)
│       ├── extensions.py         # db, bcrypt, jwt, cors
│       ├── errors.py             # manejo de errores → { "error": "..." }
│       ├── seed.py               # catálogo de muestra (equivale a data.sql)
│       ├── models/               # modelos SQLAlchemy (entidades)
│       └── routes/               # blueprints (controllers REST)
│
├── frontend/                     # React + Vite (idéntico a la versión Java)
│   └── src/...
│
├── README.md                     # este archivo
└── INSTRUCCIONES.md              # guía PostgreSQL + cómo agregar productos/fotos
```

---

## Aviso legal

Las URLs de imagen apuntan a `images.elit.com.ar` (sitio del que se inspiró el catálogo). Este sitio
**no realiza ventas reales** y no tiene relación con elit.com.ar. Las marcas y productos pertenecen a
sus respectivos dueños y se usan únicamente con fines educativos.

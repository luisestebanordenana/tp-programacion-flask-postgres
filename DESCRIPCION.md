# Cultura Gamer — Descripción general del proyecto

TP universitario para la materia **Programación Avanzada**. Simula un e-commerce de hardware y periféricos gamer, inspirado en elit.com.ar. No realiza ventas reales; es un ejercicio educativo.

---

## Objetivo

Construir una aplicación web full-stack con backend REST, base de datos relacional y frontend SPA, replicando el contrato de API de una versión equivalente en Java/Spring Boot + MySQL.

---

## Stack tecnológico

| Capa      | Tecnología                                      |
|-----------|-------------------------------------------------|
| Frontend  | React 18 + Vite + React Router + Axios          |
| Backend   | Python 3 + Flask + SQLAlchemy                   |
| Base de datos | PostgreSQL 16                               |
| Autenticación | JWT (Flask-JWT-Extended) + BCrypt           |
| Despliegue | Docker + Docker Compose                        |

---

## Arquitectura

El proyecto sigue una arquitectura cliente-servidor de tres capas:

```
[Navegador]
    │  HTTP (puerto 5173)
    ▼
[Frontend — React/Vite]
    │  /api/* → proxy → puerto 8080
    ▼
[Backend — Flask REST API]
    │  SQLAlchemy ORM
    ▼
[Base de datos — PostgreSQL]
```

El frontend y el backend se levantan como servicios independientes (o contenedores Docker). El proxy de Vite redirige todas las llamadas `/api/*` al backend en el puerto 8080, evitando problemas de CORS en desarrollo.

---

## Módulos del backend

| Módulo | Descripción |
|--------|-------------|
| `app/config.py` | Lee variables de entorno (`.env`) y configura la conexión a la base |
| `app/extensions.py` | Inicializa SQLAlchemy, BCrypt, JWT y CORS |
| `app/models/` | Modelos ORM: `Usuario`, `Categoria`, `Producto`, `Orden`, `OrdenItem` |
| `app/routes/` | Blueprints REST: `auth`, `productos`, `categorias`, `ordenes` |
| `app/seed.py` | Carga inicial de 9 categorías y 29 productos al primer arranque |
| `app/errors.py` | Manejo centralizado de errores → respuestas `{ "error": "..." }` |
| `run.py` | Punto de entrada: crea la base si no existe y arranca el servidor |

---

## Endpoints principales

| Método | Ruta | Auth | Descripción |
|--------|------|------|-------------|
| POST | `/api/auth/register` | No | Registro de usuario |
| POST | `/api/auth/login` | No | Login → token JWT |
| GET | `/api/productos` | No | Listado con filtros opcionales |
| GET | `/api/productos/{id}` | No | Detalle de producto |
| GET | `/api/categorias` | No | Listado de categorías |
| POST | `/api/ordenes/checkout` | Sí | Crear orden desde carrito |
| GET | `/api/ordenes/mis-ordenes` | Sí | Historial de órdenes del usuario |

Los filtros disponibles en `/api/productos` son: `?texto=`, `?categoriaId=`, `?precioMin=`, `?precioMax=`.

---

## Modelo de datos

```
usuarios
  └── ordenes (1:N)
        └── orden_items (1:N)
              └── productos (N:1)
                    └── categorias (N:1)
```

- Un usuario puede tener múltiples órdenes.
- Cada orden tiene uno o más ítems, cada uno vinculado a un producto.
- Los productos pertenecen a una categoría.

---

## Cómo levantar el proyecto

### Con Docker (recomendado)

```bash
docker compose up --build
```

Levanta los tres servicios: base de datos, backend y frontend.

### Sin Docker

1. Tener PostgreSQL corriendo en `localhost:5432` con usuario y base `culturagamer`.
2. Backend:
   ```bash
   cd backend && python3 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt && python run.py
   ```
3. Frontend:
   ```bash
   cd frontend && npm install && npm run dev
   ```

Al primer arranque el seed carga el catálogo automáticamente. Los reinicios posteriores conservan los datos.

---

## Relación con la versión Java

Este proyecto es un **port** de una versión equivalente en Java/Spring Boot + MySQL. El frontend React es idéntico en ambas versiones y el contrato de la API REST es el mismo, por lo que son intercambiables.

| Java / Spring Boot | Python / Flask |
|--------------------|----------------|
| JPA / Hibernate | SQLAlchemy |
| `@RestController` | Blueprints |
| Spring Security + JWT | Flask-JWT-Extended |
| `data.sql` | `app/seed.py` |
| `application.properties` | `app/config.py` + `.env` |

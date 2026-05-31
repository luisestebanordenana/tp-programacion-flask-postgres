# Instrucciones — Cultura Gamer (Flask + PostgreSQL)

Guía operativa para:
1. [Instalar y configurar PostgreSQL](#1-instalar-y-configurar-postgresql)
2. [Configurar el backend Flask](#2-configurar-el-backend-flask)
3. [Agregar productos y fotos al catálogo](#3-agregar-productos-y-fotos-al-catalogo)
4. [Reiniciar la base de datos desde cero](#4-reiniciar-la-base-de-datos-desde-cero)
5. [Troubleshooting frecuente](#5-troubleshooting-frecuente)

---

## 1. Instalar y configurar PostgreSQL

### Opción A — PostgreSQL nativo en Linux (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install -y postgresql
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

Entrar como el superusuario `postgres`:

```bash
sudo -u postgres psql
```

### Opción B — PostgreSQL con Docker (más simple para TP)

```bash
docker run --name cg-postgres \
  -e POSTGRES_USER=culturagamer \
  -e POSTGRES_PASSWORD=culturagamer \
  -e POSTGRES_DB=culturagamer \
  -p 5432:5432 \
  -d postgres:16
```

Con Docker ya quedan creados el usuario, la password y la base — podés saltar directo
a la [sección 2](#2-configurar-el-backend-flask).

### Crear el usuario y la base (si instalaste PostgreSQL nativo)

Dentro de `psql` (como `postgres`):

```sql
-- CREATEDB permite que la app cree la base sola si no existe
CREATE USER culturagamer WITH PASSWORD 'culturagamer' CREATEDB;
CREATE DATABASE culturagamer OWNER culturagamer;
GRANT ALL PRIVILEGES ON DATABASE culturagamer TO culturagamer;
```

Salí con `\q`.

> **Sobre el "crear la base sola":** si el usuario tiene `CREATEDB`, `run.py` crea la base
> `culturagamer` automáticamente en el primer arranque (igual que el `createDatabaseIfNotExist=true`
> de la versión Java). Si no tiene ese permiso, creala a mano con el `CREATE DATABASE` de arriba.

### Si querés cambiar usuario / password / host / puerto

Editá `backend/.env` (copiado de `.env.example`):

```env
DB_USER=tu_usuario
DB_PASSWORD=tu_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=culturagamer
```

O definí directamente la URL completa (tiene prioridad):

```env
DATABASE_URL=postgresql://tu_usuario:tu_password@localhost:5432/culturagamer
```

---

## 2. Configurar el backend Flask

```bash
cd backend
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # y ajustá credenciales si hace falta
python run.py
```

Si todo está bien vas a ver en la consola algo como:

```
[seed] Catálogo cargado: 9 categorías y 29 productos.
 * Running on http://0.0.0.0:8080
```

> En Linux, si `python3 -m venv venv` falla con un error de `ensurepip`, instalá el paquete:
> `sudo apt install python3-venv`.

---

## 3. Agregar productos y fotos al catálogo

Hay **tres formas**, de la más rápida a la más permanente.

### Forma A — Directo en la base (rápido, no sobrevive a un `DROP DATABASE`)

```bash
psql -U culturagamer -d culturagamer -h localhost
```

```sql
INSERT INTO productos (nombre, descripcion, precio, stock, imagen_url, marca, categoria_id)
VALUES ('Mi producto nuevo', 'Una descripción copada', 199999.00, 10,
        'https://images.elit.com.ar/p/12345/i/abcde_m.webp', 'MarcaX', 8);
```

Notas:
- `categoria_id` debe existir (`SELECT id, nombre FROM categorias;`).
- No hace falta poner `id`: la columna es autoincremental (`SERIAL`).
- El producto aparece al instante en `http://localhost:5173/catalogo`.

### Forma B — Editar `app/seed.py` (queda versionado en Git)

1. Abrí `backend/app/seed.py`.
2. Agregá una tupla a la lista `productos` siguiendo el formato existente:

```python
("Mi producto nuevo", "Descripción copada", "199999.00", 10,
 "https://URL_DE_LA_FOTO", "MarcaX", 8),
```

   El último número es el **número de categoría** (1–9, ver el dict `categorias` arriba en el archivo).
3. Como el seed solo corre cuando la base está **vacía**, para verlo cargado tenés que
   reiniciar la base (ver [sección 4](#4-reiniciar-la-base-de-datos-desde-cero)).

### Forma C — Agregar categorías nuevas

Editá el dict `categorias` en `app/seed.py`:

```python
10: Categoria(nombre="Coolers", descripcion="Sistemas de refrigeración por aire y líquido"),
```

Y reiniciá la base para que se cargue.

### Cómo conseguir una URL de imagen

- **elit.com.ar**: buscá el producto, click derecho sobre la foto → "Copiar dirección de imagen".
  Vas a obtener algo como `https://images.elit.com.ar/p/12345/i/abcde_m.webp`.
- **Sitio del fabricante** (logitech.com, amd.com, etc.): puede romperse si reorganizan su CDN.
- **Placeholder**: `https://placehold.co/600x600/333333/ffffff/png?text=Mi+Producto`.

Si una URL falla, el frontend muestra un placeholder gris "Sin imagen" (fallback automático).

---

## 4. Reiniciar la base de datos desde cero

Para volver al estado inicial (limpio + datos del seed):

```bash
psql -U postgres -c "DROP DATABASE culturagamer;"
```

Luego rearrancá el backend:

```bash
cd backend
source venv/bin/activate
python run.py
```

La app va a: crear la base (si el usuario tiene `CREATEDB`), recrear las tablas y correr el seed.

> Alternativa sin borrar toda la base: borrar solo el contenido y dejar que el seed recargue.
> ```sql
> TRUNCATE orden_items, ordenes, productos, categorias, usuarios RESTART IDENTITY CASCADE;
> ```
> Después rearrancá el backend (el seed vuelve a cargar el catálogo porque `categorias` quedó vacía).

---

## 5. Troubleshooting frecuente

### `connection to server at "localhost" ... failed`

PostgreSQL no está corriendo o no escucha en `localhost:5432`. Verificá:

```bash
sudo systemctl status postgresql   # nativo
docker ps                          # contenedor Docker
```

### `password authentication failed for user "culturagamer"`

La password en `.env` no coincide con la del usuario en PostgreSQL. Re-creá el usuario
(sección 1) o corregí `DB_PASSWORD` en `.env`.

### `database "culturagamer" does not exist` y no se crea sola

El usuario no tiene permiso `CREATEDB`. Otorgáselo o creá la base a mano:

```sql
ALTER USER culturagamer CREATEDB;
-- o bien:
CREATE DATABASE culturagamer OWNER culturagamer;
```

### `No module named 'flask'` (o similar) al arrancar

No activaste el venv o no instalaste las dependencias:

```bash
cd backend && source venv/bin/activate && pip install -r requirements.txt
```

### El frontend carga pero las llamadas dan error de CORS / 404

- Verificá que el backend esté en el puerto **8080** (es el que espera el proxy de Vite).
- El proxy está en `frontend/vite.config.js` apuntando a `http://localhost:8080`.

### Ver qué quedó en la base

```bash
psql -U culturagamer -d culturagamer -h localhost

culturagamer=> \dt                                  -- listar tablas
culturagamer=> SELECT id, nombre, precio, stock FROM productos;
culturagamer=> SELECT * FROM categorias;
culturagamer=> SELECT * FROM usuarios;               -- usuarios registrados
culturagamer=> SELECT * FROM ordenes;                -- órdenes realizadas
culturagamer=> SELECT * FROM orden_items;            -- detalle de cada orden
```

---

## Apéndice — Productos con imagen placeholder

El seed carga 29 productos. La mayoría tienen fotos reales de `images.elit.com.ar`.
Cuatro usan placeholders y quizás quieras reemplazarlos:

| Producto                       | Estado de la foto            |
|--------------------------------|------------------------------|
| AMD Radeon RX 7600 8GB         | **Placeholder** — reemplazar |
| G.Skill Trident Z5 RGB 32GB    | **Placeholder** — reemplazar |
| LG UltraGear 24" 144Hz         | **Placeholder** — reemplazar |
| AOC CQ32G2S 32" Curved         | **Placeholder** — reemplazar |

Para reemplazar una URL en una base ya cargada:

```sql
UPDATE productos SET imagen_url = 'https://NUEVA_URL.webp' WHERE nombre = 'AMD Radeon RX 7600 8GB';
```

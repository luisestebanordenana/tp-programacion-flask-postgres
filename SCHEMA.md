# Schema de la Base de Datos

## Diagrama de relaciones

```
categorias          productos               orden_items          ordenes
----------          ---------               -----------          -------
id (PK)    <──┐    id (PK)        <──┐    id (PK)             id (PK)
nombre         └─── categoria_id      └─── producto_id         usuario_id ──> usuarios.id
descripcion         nombre                  orden_id ──────────> id
                    descripcion             cantidad
                    precio                  precio_unitario
                    stock
                    imagen_url
                    marca
```

## Tablas

### `categorias`
| Columna | Tipo | Restricciones |
|---|---|---|
| id | INTEGER | PK |
| nombre | VARCHAR(80) | NOT NULL, UNIQUE |
| descripcion | VARCHAR(255) | |

---

### `usuarios`
| Columna | Tipo | Restricciones |
|---|---|---|
| id | INTEGER | PK |
| username | VARCHAR(80) | NOT NULL, UNIQUE |
| email | VARCHAR(150) | NOT NULL, UNIQUE |
| password | VARCHAR(255) | NOT NULL (hash BCrypt) |
| nombre | VARCHAR(100) | |
| rol | VARCHAR(20) | NOT NULL, default `'USER'` |

---

### `productos`
| Columna | Tipo | Restricciones |
|---|---|---|
| id | INTEGER | PK |
| nombre | VARCHAR(200) | NOT NULL |
| descripcion | VARCHAR(1000) | |
| precio | NUMERIC(12,2) | NOT NULL |
| stock | INTEGER | NOT NULL |
| imagen_url | VARCHAR(500) | |
| marca | VARCHAR(80) | |
| categoria_id | INTEGER | FK → `categorias.id` |

---

### `ordenes`
| Columna | Tipo | Restricciones |
|---|---|---|
| id | INTEGER | PK |
| usuario_id | INTEGER | NOT NULL, FK → `usuarios.id` |
| fecha | TIMESTAMP | NOT NULL, default `now()` |
| total | NUMERIC(12,2) | NOT NULL |
| estado | VARCHAR(30) | NOT NULL, default `'CONFIRMADA'` |

---

### `orden_items`
| Columna | Tipo | Restricciones |
|---|---|---|
| id | INTEGER | PK |
| orden_id | INTEGER | NOT NULL, FK → `ordenes.id` (cascade delete) |
| producto_id | INTEGER | NOT NULL, FK → `productos.id` |
| cantidad | INTEGER | NOT NULL |
| precio_unitario | NUMERIC(12,2) | NOT NULL |

## Notas

- `precio_unitario` en `orden_items` guarda el precio al momento de la compra, independiente de cambios futuros en `productos.precio`.
- Al eliminar una `orden` se eliminan en cascada todos sus `orden_items`.
- Las contraseñas en `usuarios` se almacenan hasheadas con BCrypt, nunca en texto plano.

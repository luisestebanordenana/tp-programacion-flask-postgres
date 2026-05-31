"""
Datos de muestra para Cultura Gamer (equivalente a data.sql del backend Java).
Se ejecuta automáticamente al iniciar la app, solo si la base está vacía.

Tecnologías: Flask-SQLAlchemy (db.session) para insertar las filas iniciales.

Las URLs de imagen apuntan a images.elit.com.ar (sitio donde se inspiró el catálogo,
TP universitario sin fines comerciales). Si alguna URL falla, ver INSTRUCCIONES.md.
"""
from decimal import Decimal

from .extensions import db
from .models import Categoria, Producto

ELIT = "https://images.elit.com.ar/p"


def seed_data():
    """Carga categorías y productos si la base todavía no tiene datos."""
    if Categoria.query.first() is not None:
        return  # ya hay datos cargados, no duplicamos

    # ---------- CATEGORIAS ----------
    categorias = {
        1: Categoria(nombre="Procesadores", descripcion="CPUs Intel y AMD"),
        2: Categoria(nombre="Placas de Video", descripcion="GPUs NVIDIA y AMD para gaming"),
        3: Categoria(nombre="Memorias RAM", descripcion="Modulos DDR4 y DDR5"),
        4: Categoria(nombre="Almacenamiento", descripcion="SSDs NVMe, SATA y discos rigidos"),
        5: Categoria(nombre="Motherboards", descripcion="Placas madre para Intel y AMD"),
        6: Categoria(nombre="Fuentes", descripcion="Fuentes de alimentacion 80 Plus"),
        7: Categoria(nombre="Gabinetes", descripcion="Gabinetes gamer con vidrio templado"),
        8: Categoria(nombre="Perifericos", descripcion="Teclados, mouses y auriculares gamer"),
        9: Categoria(nombre="Monitores", descripcion="Monitores gaming de alta tasa de refresco"),
    }
    db.session.add_all(categorias.values())
    db.session.flush()  # asigna ids autoincrementales a las categorías

    # ---------- PRODUCTOS ----------
    # (nombre, descripcion, precio, stock, imagen_url, marca, categoria_nro)
    productos = [
        # Procesadores
        ("AMD Ryzen 5 5600", "6 nucleos / 12 hilos, 3.5GHz base, socket AM4. Ideal gaming 1080p.",
         "280000.00", 15, f"{ELIT}/15768/i/lYKRB_m.webp", "AMD", 1),
        ("AMD Ryzen 7 7700X", "8 nucleos / 16 hilos, 4.5GHz base, socket AM5. Rendimiento high-end.",
         "650000.00", 10, f"{ELIT}/16255/i/BuIYq_m.webp", "AMD", 1),
        ("Intel Core i5-13400F", "10 nucleos (6P + 4E), 2.5GHz base, socket LGA1700. Sin graficos integrados.",
         "420000.00", 12, f"{ELIT}/16726/i/NmCfW_m.webp", "Intel", 1),
        ("AMD Ryzen 7 5700X", "8 nucleos / 16 hilos, 3.4GHz base, socket AM4. Excelente relacion precio/rendimiento.",
         "380000.00", 8, f"{ELIT}/15767/i/FUvu3_m.webp", "AMD", 1),

        # Placas de Video
        ("GIGABYTE RTX 4060 Windforce OC 8GB", "Ray tracing y DLSS 3. Ideal 1080p y 1440p en juegos modernos.",
         "620000.00", 10, f"{ELIT}/16890/i/9x741_m.webp", "GIGABYTE", 2),
        ("MSI RTX 4060 Gaming X 8GB", "Version premium con triple ventilador y refrigeracion mejorada.",
         "720000.00", 6, f"{ELIT}/17406/i/HBvHS_m.webp", "MSI", 2),
        ("AMD Radeon RX 7600 8GB", "GPU AMD para 1080p competitivo, gran relacion precio/rendimiento.",
         "540000.00", 9, "https://placehold.co/600x600/ed1c24/ffffff/png?text=RX+7600", "AMD", 2),
        ("GIGABYTE Radeon RX 6800 Gaming OC 16GB", "16GB GDDR6, ideal para 1440p y 4K en muchos titulos.",
         "1050000.00", 5, f"{ELIT}/15436/i/Jbd1v_m.webp", "GIGABYTE", 2),

        # Memorias RAM
        ("Crucial 16GB DDR4 3200MHz", "Memoria UDIMM DDR4. Compatible con AMD AM4 e Intel LGA1200/1700.",
         "85000.00", 25, f"{ELIT}/17435/i/SKyd5_m.webp", "Crucial", 3),
        ("Kingston Fury Beast 16GB DDR5 5600MHz", "DDR5 de alto rendimiento. Ideal para Ryzen 7000 e Intel 13/14 gen.",
         "150000.00", 18, f"{ELIT}/17338/i/d5iuL_m.webp", "Kingston", 3),
        ("G.Skill Trident Z5 RGB 32GB DDR5", "Kit 2x16GB DDR5 6400MHz con iluminacion RGB.",
         "285000.00", 12, "https://placehold.co/600x600/333333/00ffff/png?text=Trident+Z5+RGB", "G.Skill", 3),

        # Almacenamiento
        ("Kingston NV2 1TB NVMe", "SSD M.2 NVMe PCIe 4.0. Hasta 3500MB/s lectura.",
         "78000.00", 30, f"{ELIT}/16555/i/wBwNb_m.webp", "Kingston", 4),
        ("Kingston NV2 2TB NVMe", "SSD M.2 NVMe PCIe 4.0 de gran capacidad. 3500MB/s lectura.",
         "145000.00", 14, f"{ELIT}/16556/i/PwzcZ_m.webp", "Kingston", 4),
        ("Seagate IronWolf 4TB SATA", 'Disco rigido 3.5" SATA 6Gb/s. Ideal almacenamiento masivo y NAS.',
         "175000.00", 20, f"{ELIT}/8060/i/9lEtv_m.webp", "Seagate", 4),
        ("Kingston KC3000 4TB NVMe", "SSD M.2 NVMe PCIe 4.0 de alta gama. 7000MB/s lectura.",
         "420000.00", 6, f"{ELIT}/16826/i/EC5EO_m.webp", "Kingston", 4),

        # Motherboards
        ("GIGABYTE B550 Aorus Elite V2", "Motherboard ATX para AMD AM4. PCIe 4.0, DDR4.",
         "205000.00", 10, f"{ELIT}/10412/i/aAFPB_m.webp", "GIGABYTE", 5),
        ("MSI PRO A620M-E AM5 DDR5", "Motherboard mATX para AMD AM5 (Ryzen 7000). DDR5.",
         "240000.00", 8, f"{ELIT}/16771/i/KiX7i_m.webp", "MSI", 5),
        ("GIGABYTE Z790 Aorus Pro X DDR5", "Motherboard ATX para Intel LGA1700. DDR5, ideal para i7/i9.",
         "480000.00", 6, f"{ELIT}/17347/i/3cW5o_m.webp", "GIGABYTE", 5),

        # Fuentes
        ("Thermaltake Smart 700W 80+ White", "Fuente 700W certificada 80 Plus. Ideal PCs gamer gama media.",
         "85000.00", 22, f"{ELIT}/8695/i/80sVM_m.webp", "Thermaltake", 6),
        ("Thermaltake Toughpower GF1 850W 80+ Gold", "Fuente 850W modular 80 Plus Gold. Para builds high-end.",
         "195000.00", 10, f"{ELIT}/16076/i/f6nkt_m.webp", "Thermaltake", 6),
        ("Cooler Master MWE Gold 750W", "Fuente 750W certificada 80 Plus Gold, semi-modular.",
         "155000.00", 12, f"{ELIT}/18696/i/cMqj3_m.webp", "Cooler Master", 6),

        # Gabinetes
        ("Cooler Master MasterBox Q500L", "Gabinete mid tower con panel lateral acrilico. Diseno minimalista.",
         "95000.00", 15, f"{ELIT}/9383/i/7uHiy_m.webp", "Cooler Master", 7),
        ("Cooler Master Elite 502 ARGB", "Gabinete ATX con flujo de aire premium y ventiladores ARGB incluidos.",
         "145000.00", 9, f"{ELIT}/19250/i/rOfqv_m.webp", "Cooler Master", 7),

        # Perifericos
        ("Logitech G502 HERO", "Mouse gamer 25.600 DPI, 11 botones programables, peso ajustable.",
         "65000.00", 30, f"{ELIT}/7831/i/OLZ9j_m.webp", "Logitech", 8),
        ("Logitech G Pro TKL KDA", "Teclado mecanico gaming TKL con switches GX. Edicion League of Legends KDA.",
         "195000.00", 12, f"{ELIT}/14733/i/uSzrq_m.webp", "Logitech", 8),
        ("HyperX Cloud III", "Auriculares gamer con drivers de 53mm y microfono desmontable.",
         "90000.00", 18, f"{ELIT}/17220/i/7LBGn_m.webp", "HyperX", 8),

        # Monitores
        ('Cooler Master 27" FHD 240Hz Curved', "Monitor curvo FHD 240Hz, 1ms. Ideal esports.",
         "320000.00", 10, f"{ELIT}/16618/i/pnP5l_m.webp", "Cooler Master", 9),
        ('LG UltraGear 24" 144Hz', "Monitor IPS Full HD 144Hz, 1ms, ideal para esports.",
         "185000.00", 14, "https://placehold.co/600x600/a50034/ffffff/png?text=LG+UltraGear", "LG", 9),
        ('AOC CQ32G2S 32" Curved', "Monitor curvo QHD 165Hz de 32 pulgadas, gran inmersion.",
         "380000.00", 7, "https://placehold.co/600x600/e60012/000000/png?text=AOC+CQ32G2S", "AOC", 9),
    ]

    for nombre, descripcion, precio, stock, imagen_url, marca, cat_nro in productos:
        db.session.add(
            Producto(
                nombre=nombre,
                descripcion=descripcion,
                precio=Decimal(precio),
                stock=stock,
                imagen_url=imagen_url,
                marca=marca,
                categoria=categorias[cat_nro],
            )
        )

    db.session.commit()
    print(f"[seed] Catálogo cargado: {len(categorias)} categorías y {len(productos)} productos.")

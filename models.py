# models.py
from dataclasses import dataclass


@dataclass
class Producto:
    id: int
    nombre: str
    genero: str
    marca: str
    precio: float
    colores: dict
    calificacion: float = 4.5


@dataclass
class ItemCarrito:
    producto: Producto
    color: str
    talla: int
    cantidad: int
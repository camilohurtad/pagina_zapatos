# data.py
from models import Producto


def cargar_productos():
    return [
        Producto(
            id=1,
            nombre="Nike Air Zoom",
            genero="Dama",
            marca="Nike",
            precio=120.0,
            colores={
                "Negro": {34: 2, 35: 0, 36: 4, 37: 1, 38: 0, 39: 0, 40: 3},
                "Blanco": {34: 0, 35: 0, 36: 0, 37: 0, 38: 0, 39: 0, 40: 0},
                "Rojo": {34: 1, 35: 1, 36: 0, 37: 2, 38: 2, 39: 0, 40: 0},
            },
            calificacion=4.8
        ),
        Producto(
            id=2,
            nombre="Adidas Runner Pro",
            genero="Hombre",
            marca="Adidas",
            precio=110.0,
            colores={
                "Negro": {38: 5, 39: 4, 40: 0, 41: 2, 42: 1, 43: 0, 44: 0},
                "Azul": {38: 0, 39: 0, 40: 0, 41: 0, 42: 0, 43: 0, 44: 0},
            },
            calificacion=4.4
        ),
        Producto(
            id=3,
            nombre="Puma Street",
            genero="Niños",
            marca="Puma",
            precio=90.0,
            colores={
                "Blanco": {25: 2, 26: 2, 27: 1, 28: 0, 29: 1, 30: 0, 31: 0},
                "Verde": {25: 0, 26: 0, 27: 0, 28: 0, 29: 0, 30: 0, 31: 0},
            },
            calificacion=4.2
        ),
        Producto(
            id=4,
            nombre="New Balance Urban",
            genero="Hombre",
            marca="New Balance",
            precio=140.0,
            colores={
                "Gris": {38: 0, 39: 0, 40: 0, 41: 0, 42: 0, 43: 0, 44: 0}
            },
            calificacion=4.9
        )
    ]
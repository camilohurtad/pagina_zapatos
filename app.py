# app.py
import tkinter as tk
from tkinter import messagebox

from styles import *
from models import ItemCarrito
from data import cargar_productos

# IMPORTANTE: ARCHIVO NUEVO PARA GROQ
from groq_ai import preguntar_groq


class TiendaZapatosApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tienda de Zapatos - Nike Style PRO")
        self.root.geometry("1300x750")
        self.root.configure(bg=BG)

        # Datos
        self.productos = cargar_productos()
        self.carrito = []
        self.favoritos = []

        # Variables filtros
        self.filtro_genero = tk.StringVar(value="Todos")
        self.filtro_color = tk.StringVar(value="Todos")
        self.filtro_talla = tk.StringVar(value="Todos")
        self.filtro_precio = tk.StringVar(value="Todos")
        self.filtro_marca = tk.StringVar(value="Todos")
        self.ordenar_por = tk.StringVar(value="Más vendidos")

        # Producto seleccionado
        self.producto_seleccionado = None
        self.color_seleccionado = tk.StringVar(value="Ninguno")
        self.talla_seleccionada = tk.StringVar(value="Ninguna")
        self.cantidad_seleccionada = tk.IntVar(value=1)

        # UI
        self.crear_navbar()
        self.crear_contenedor()
        self.mostrar_home()

    # ==========================
    # CONTENEDOR
    # ==========================
    def crear_contenedor(self):
        self.contenedor = tk.Frame(self.root, bg=BG)
        self.contenedor.pack(fill=tk.BOTH, expand=True)

    def limpiar(self):
        for w in self.contenedor.winfo_children():
            w.destroy()

    # ==========================
    # NAVBAR
    # ==========================
    def crear_navbar(self):
        navbar = tk.Frame(self.root, bg=GRAY_DARK, height=60)
        navbar.pack(fill=tk.X)

        tk.Label(navbar, text="NIKE STYLE SHOP", fg="white", bg=GRAY_DARK,
                 font=("Arial", 16, "bold")).pack(side=tk.LEFT, padx=20)

        tk.Button(navbar, text="HOME", command=self.mostrar_home,
                  bg=GRAY_DARK, fg="white", bd=0,
                  font=("Arial", 11, "bold")).pack(side=tk.LEFT, padx=10)

        tk.Button(navbar, text="CATÁLOGO", command=self.mostrar_catalogo,
                  bg=GRAY_DARK, fg="white", bd=0,
                  font=("Arial", 11, "bold")).pack(side=tk.LEFT, padx=10)

        tk.Button(navbar, text="FAVORITOS", command=self.mostrar_favoritos,
                  bg=GRAY_DARK, fg="white", bd=0,
                  font=("Arial", 11, "bold")).pack(side=tk.LEFT, padx=10)

        # BOTÓN IA GROQ
        tk.Button(navbar, text="🤖 ASISTENTE IA", command=self.mostrar_chat_ia,
                  bg=GREEN, fg="white", bd=0,
                  font=("Arial", 11, "bold"),
                  padx=15, pady=8).pack(side=tk.RIGHT, padx=10)

        tk.Button(navbar, text="🛒 CARRITO", command=self.mostrar_carrito,
                  bg=RED, fg="white", bd=0,
                  font=("Arial", 11, "bold"),
                  padx=15, pady=8).pack(side=tk.RIGHT, padx=20)

    # ==========================
    # HOME
    # ==========================
    def mostrar_home(self):
        self.limpiar()

        hero = tk.Frame(self.contenedor, bg=WHITE,
                        highlightbackground=GRAY_LIGHT,
                        highlightthickness=1)
        hero.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)

        tk.Label(hero, text="Bienvenido a Nike Style Shop",
                 font=("Arial", 28, "bold"),
                 bg=WHITE).pack(pady=20)

        tk.Label(hero, text="Compra zapatos deportivos por género, color y talla.",
                 font=("Arial", 14),
                 bg=WHITE).pack(pady=10)

        tk.Button(hero, text="Ver Catálogo", command=self.mostrar_catalogo,
                  bg=BLUE, fg="white",
                  font=("Arial", 14, "bold"),
                  bd=0, padx=25, pady=12).pack(pady=20)

    # ==========================
    # CHAT IA GROQ
    # ==========================
    def mostrar_chat_ia(self):
        ventana = tk.Toplevel(self.root)
        ventana.title("🤖 Asistente IA - Groq")
        ventana.geometry("650x550")
        ventana.configure(bg=BG)

        tk.Label(ventana, text="🤖 Asistente Inteligente (Groq AI)",
                 font=("Arial", 16, "bold"), bg=BG).pack(pady=10)

        tk.Label(ventana, text="Pregúntame por tallas, colores, marcas o recomendaciones.",
                 font=("Arial", 11), bg=BG).pack(pady=5)

        chat_area = tk.Text(ventana, height=22, width=80, state="disabled", wrap="word")
        chat_area.pack(padx=15, pady=10)

        entrada = tk.Entry(ventana, font=("Arial", 12))
        entrada.pack(fill=tk.X, padx=15, pady=10)

        def enviar():
            mensaje = entrada.get().strip()
            if not mensaje:
                return

            entrada.delete(0, tk.END)

            chat_area.config(state="normal")
            chat_area.insert(tk.END, f"Tú: {mensaje}\n")
            chat_area.config(state="disabled")
            chat_area.see(tk.END)

            try:
                respuesta = preguntar_groq(mensaje, self.productos)

                chat_area.config(state="normal")
                chat_area.insert(tk.END, f"IA: {respuesta}\n\n")
                chat_area.config(state="disabled")
                chat_area.see(tk.END)

            except Exception as e:
                messagebox.showerror("Error IA", f"No se pudo conectar con Groq.\n\n{e}")

        tk.Button(ventana, text="Enviar", command=enviar,
                  bg=BLUE, fg="white",
                  font=("Arial", 12, "bold"),
                  bd=0, padx=20, pady=8).pack(pady=5)

    # ==========================
    # FAVORITOS
    # ==========================
    def mostrar_favoritos(self):
        self.limpiar()
        tk.Label(self.contenedor, text="FAVORITOS",
                 font=FONT_TITLE, bg=BG).pack(pady=20)

        if not self.favoritos:
            tk.Label(self.contenedor, text="No hay productos en favoritos.",
                     font=FONT_TEXT, bg=BG).pack(pady=20)
            return

        for p in self.favoritos:
            self.crear_tarjeta_producto(self.contenedor, p)

    def agregar_favorito(self, producto):
        if producto not in self.favoritos:
            self.favoritos.append(producto)
            messagebox.showinfo("Favoritos", f"{producto.nombre} agregado a favoritos.")
        else:
            messagebox.showinfo("Favoritos", "Este producto ya está en favoritos.")

    # ==========================
    # CATÁLOGO
    # ==========================
    def mostrar_catalogo(self):
        self.limpiar()

        frame_principal = tk.Frame(self.contenedor, bg=BG)
        frame_principal.pack(fill=tk.BOTH, expand=True)

        # FILTROS
        filtros = tk.Frame(frame_principal, bg=GRAY_LIGHT, width=260)
        filtros.pack(side=tk.LEFT, fill=tk.Y)

        tk.Label(filtros, text="FILTROS",
                 font=("Arial", 16, "bold"),
                 bg=GRAY_LIGHT).pack(pady=15)

        # --------------------------
        # GÉNERO
        # --------------------------
        tk.Label(filtros, text="GÉNERO",
                 font=("Arial", 12, "bold"),
                 bg=GRAY_LIGHT).pack(anchor="w", padx=15)

        for g in ["Todos", "Dama", "Hombre", "Niños"]:
            tk.Radiobutton(
                filtros, text=g,
                variable=self.filtro_genero,
                value=g,
                bg=GRAY_LIGHT,
                command=self.actualizar_filtro_tallas
            ).pack(anchor="w", padx=30)

        # --------------------------
        # COLOR
        # --------------------------
        tk.Label(filtros, text="COLOR",
                 font=("Arial", 12, "bold"),
                 bg=GRAY_LIGHT).pack(anchor="w", padx=15, pady=10)

        colores = ["Todos", "Negro", "Blanco", "Rojo", "Azul", "Gris", "Verde", "Beige", "Rosado"]
        self.menu_color = tk.OptionMenu(filtros, self.filtro_color, *colores,
                                        command=lambda _: self.actualizar_catalogo())
        self.menu_color.pack(fill=tk.X, padx=15)

        # --------------------------
        # TALLA DINÁMICO
        # --------------------------
        tk.Label(filtros, text="TALLA",
                 font=("Arial", 12, "bold"),
                 bg=GRAY_LIGHT).pack(anchor="w", padx=15, pady=10)

        self.menu_talla = tk.OptionMenu(filtros, self.filtro_talla, "Todos",
                                        command=lambda _: self.actualizar_catalogo())
        self.menu_talla.pack(fill=tk.X, padx=15)

        # --------------------------
        # PRECIO
        # --------------------------
        tk.Label(filtros, text="PRECIO",
                 font=("Arial", 12, "bold"),
                 bg=GRAY_LIGHT).pack(anchor="w", padx=15, pady=10)

        for p in ["Todos", "$0-$100", "$100-$200", "$200+"]:
            tk.Radiobutton(
                filtros, text=p,
                variable=self.filtro_precio,
                value=p,
                bg=GRAY_LIGHT,
                command=self.actualizar_catalogo
            ).pack(anchor="w", padx=30)

        # --------------------------
        # MARCA
        # --------------------------
        tk.Label(filtros, text="MARCA",
                 font=("Arial", 12, "bold"),
                 bg=GRAY_LIGHT).pack(anchor="w", padx=15, pady=10)

        marcas = ["Todos", "Nike", "Adidas", "Puma", "New Balance", "Converse", "Vans", "Reebok", "Skechers"]
        self.menu_marca = tk.OptionMenu(filtros, self.filtro_marca, *marcas,
                                        command=lambda _: self.actualizar_catalogo())
        self.menu_marca.pack(fill=tk.X, padx=15)

        # --------------------------
        # ORDENAR
        # --------------------------
        tk.Label(filtros, text="ORDENAR",
                 font=("Arial", 12, "bold"),
                 bg=GRAY_LIGHT).pack(anchor="w", padx=15, pady=10)

        opciones_sort = ["Más vendidos", "Menor precio", "Mayor precio", "Mejor calificados"]
        self.menu_sort = tk.OptionMenu(filtros, self.ordenar_por, *opciones_sort,
                                       command=lambda _: self.actualizar_catalogo())
        self.menu_sort.pack(fill=tk.X, padx=15)

        # PRODUCTOS
        self.frame_catalogo = tk.Frame(frame_principal, bg=BG)
        self.frame_catalogo.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        tk.Label(self.frame_catalogo, text="CATÁLOGO DE PRODUCTOS",
                 font=("Arial", 18, "bold"), bg=BG).pack(pady=15)

        self.frame_productos = tk.Frame(self.frame_catalogo, bg=BG)
        self.frame_productos.pack(fill=tk.BOTH, expand=True)

        self.actualizar_filtro_tallas()

    # ==========================
    # TALLAS DINÁMICAS
    # ==========================
    def actualizar_filtro_tallas(self):
        genero = self.filtro_genero.get()

        if genero == "Dama":
            tallas = ["Todos"] + [str(i) for i in range(34, 41)]
        elif genero == "Hombre":
            tallas = ["Todos"] + [str(i) for i in range(38, 45)]
        elif genero == "Niños":
            tallas = ["Todos"] + [str(i) for i in range(25, 32)]
        else:
            tallas = ["Todos"] + [str(i) for i in range(25, 45)]

        self.filtro_talla.set("Todos")

        menu = self.menu_talla["menu"]
        menu.delete(0, "end")

        for t in tallas:
            menu.add_command(label=t, command=lambda value=t: self.seleccionar_talla(value))

        self.actualizar_catalogo()

    def seleccionar_talla(self, talla):
        self.filtro_talla.set(talla)
        self.actualizar_catalogo()

    # ==========================
    # FILTRAR / ORDENAR
    # ==========================
    def aplicar_filtros(self):
        lista = self.productos[:]

        if self.filtro_genero.get() != "Todos":
            lista = [p for p in lista if p.genero == self.filtro_genero.get()]

        if self.filtro_marca.get() != "Todos":
            lista = [p for p in lista if p.marca == self.filtro_marca.get()]

        precio = self.filtro_precio.get()
        if precio == "$0-$100":
            lista = [p for p in lista if p.precio <= 100]
        elif precio == "$100-$200":
            lista = [p for p in lista if 100 < p.precio <= 200]
        elif precio == "$200+":
            lista = [p for p in lista if p.precio > 200]

        if self.filtro_color.get() != "Todos":
            lista = [p for p in lista if self.filtro_color.get() in p.colores]

        if self.filtro_talla.get() != "Todos":
            talla = int(self.filtro_talla.get())
            lista2 = []
            for p in lista:
                for c, tallas in p.colores.items():
                    if talla in tallas:
                        lista2.append(p)
                        break
            lista = lista2

        orden = self.ordenar_por.get()
        if orden == "Menor precio":
            lista.sort(key=lambda x: x.precio)
        elif orden == "Mayor precio":
            lista.sort(key=lambda x: x.precio, reverse=True)
        elif orden == "Mejor calificados":
            lista.sort(key=lambda x: x.calificacion, reverse=True)

        return lista

    def actualizar_catalogo(self):
        for w in self.frame_productos.winfo_children():
            w.destroy()

        productos_filtrados = self.aplicar_filtros()

        if not productos_filtrados:
            tk.Label(self.frame_productos, text="No hay productos con esos filtros.",
                     font=FONT_TEXT, bg=BG).pack(pady=20)
            return

        for p in productos_filtrados:
            self.crear_tarjeta_producto(self.frame_productos, p)

    # ==========================
    # TARJETAS
    # ==========================
    def producto_agotado_total(self, producto):
        for color, tallas in producto.colores.items():
            for talla, stock in tallas.items():
                if stock > 0:
                    return False
        return True

    def crear_tarjeta_producto(self, frame, producto):
        tarjeta = tk.Frame(frame, bg=WHITE,
                           highlightbackground=GRAY_LIGHT,
                           highlightthickness=1)
        tarjeta.pack(fill=tk.X, padx=25, pady=10)

        canvas = tk.Canvas(tarjeta, width=150, height=100, bg="#d1d5db", highlightthickness=0)
        canvas.grid(row=0, column=0, rowspan=4, padx=15, pady=15)
        canvas.create_text(75, 50, text="ZAPATO", font=("Arial", 14, "bold"))

        tk.Label(tarjeta, text=producto.nombre,
                 font=("Arial", 14, "bold"),
                 bg=WHITE).grid(row=0, column=1, sticky="w")

        tk.Label(tarjeta, text=f"{producto.marca} | {producto.genero}",
                 font=("Arial", 11),
                 bg=WHITE).grid(row=1, column=1, sticky="w")

        tk.Label(tarjeta, text=f"Precio: ${producto.precio}",
                 font=("Arial", 12, "bold"),
                 bg=WHITE).grid(row=2, column=1, sticky="w")

        agotado = self.producto_agotado_total(producto)
        estado = "AGOTADO" if agotado else "Disponible"
        color_estado = "red" if agotado else "green"

        tk.Label(tarjeta, text=f"Estado: {estado}",
                 font=("Arial", 11, "bold"),
                 fg=color_estado,
                 bg=WHITE).grid(row=3, column=1, sticky="w")

        botones = tk.Frame(tarjeta, bg=WHITE)
        botones.grid(row=0, column=2, rowspan=4, padx=20)

        tk.Button(botones, text="Ver detalle",
                  command=lambda p=producto: self.mostrar_detalle_producto(p),
                  bg=BLUE, fg="white", **BTN_STYLE).pack(pady=5)

        tk.Button(botones, text="♥ Favorito",
                  command=lambda p=producto: self.agregar_favorito(p),
                  bg=YELLOW, fg="white", **BTN_STYLE).pack(pady=5)

    # ==========================
    # DETALLE PRODUCTO
    # ==========================
    def mostrar_detalle_producto(self, producto):
        self.producto_seleccionado = producto
        self.color_seleccionado.set("Ninguno")
        self.talla_seleccionada.set("Ninguna")
        self.cantidad_seleccionada.set(1)

        self.limpiar()

        tk.Label(self.contenedor, text="DETALLE DEL PRODUCTO",
                 font=FONT_TITLE, bg=BG).pack(pady=15)

        frame = tk.Frame(self.contenedor, bg=WHITE,
                         highlightbackground=GRAY_LIGHT,
                         highlightthickness=1)
        frame.pack(padx=30, pady=15, fill=tk.X)

        canvas = tk.Canvas(frame, width=220, height=160, bg="#d1d5db", highlightthickness=0)
        canvas.grid(row=0, column=0, rowspan=6, padx=20, pady=20)
        canvas.create_text(110, 80, text="IMAGEN\nZAPATO", font=("Arial", 16, "bold"))

        tk.Label(frame, text=producto.nombre,
                 font=("Arial", 18, "bold"),
                 bg=WHITE).grid(row=0, column=1, sticky="w")

        tk.Label(frame, text=f"Marca: {producto.marca}",
                 bg=WHITE).grid(row=1, column=1, sticky="w")

        tk.Label(frame, text=f"Género: {producto.genero}",
                 bg=WHITE).grid(row=2, column=1, sticky="w")

        tk.Label(frame, text=f"Precio: ${producto.precio}",
                 font=("Arial", 14, "bold"),
                 bg=WHITE).grid(row=3, column=1, sticky="w")

        tk.Label(frame, text=f"Calificación: {producto.calificacion} ⭐",
                 bg=WHITE).grid(row=4, column=1, sticky="w")

        tk.Label(frame, text="Seleccionar Color:",
                 font=("Arial", 12, "bold"),
                 bg=WHITE).grid(row=5, column=1, sticky="w")

        colores_disponibles = list(producto.colores.keys())
        tk.OptionMenu(frame, self.color_seleccionado, *colores_disponibles).grid(row=5, column=2, padx=10)

        tk.Button(self.contenedor, text="Confirmar Color",
                  command=self.validar_color,
                  bg=BLUE, fg="white",
                  font=("Arial", 12, "bold"),
                  bd=0, padx=20, pady=8).pack(pady=10)

        self.frame_tallas = tk.Frame(self.contenedor, bg=BG)
        self.frame_tallas.pack(pady=10)

        self.frame_cantidad = tk.Frame(self.contenedor, bg=BG)
        self.frame_cantidad.pack(pady=10)

        self.btn_add_carrito = tk.Button(
            self.contenedor,
            text="AÑADIR AL CARRITO",
            command=self.agregar_al_carrito,
            bg=GREEN, fg="white",
            font=("Arial", 14, "bold"),
            bd=0, padx=30, pady=10,
            state="disabled"
        )
        self.btn_add_carrito.pack(pady=20)

        tk.Button(self.contenedor, text="Volver al catálogo",
                  command=self.mostrar_catalogo,
                  bg="#6b7280", fg="white",
                  bd=0, padx=20, pady=8).pack(pady=10)

    # ==========================
    # VALIDACIONES STOCK
    # ==========================
    def validar_color(self):
        producto = self.producto_seleccionado
        color = self.color_seleccionado.get()

        if color == "Ninguno":
            messagebox.showwarning("Color", "Debes seleccionar un color.")
            return

        stock_total = sum(producto.colores[color].values())
        if stock_total <= 0:
            messagebox.showerror("COLOR AGOTADO", "Este color no está disponible.")
            self.btn_add_carrito.config(state="disabled")
            return

        for w in self.frame_tallas.winfo_children():
            w.destroy()

        tk.Label(self.frame_tallas, text="Seleccionar Talla",
                 font=FONT_SUBTITLE, bg=BG).pack()

        tallas = sorted(list(producto.colores[color].keys()))
        self.talla_seleccionada.set("Ninguna")

        tk.OptionMenu(self.frame_tallas, self.talla_seleccionada, *tallas).pack(pady=5)

        tk.Button(self.frame_tallas, text="Confirmar Talla",
                  command=self.validar_talla,
                  bg=BLUE, fg="white", **BTN_STYLE).pack(pady=10)

    def validar_talla(self):
        producto = self.producto_seleccionado
        color = self.color_seleccionado.get()

        if self.talla_seleccionada.get() == "Ninguna":
            messagebox.showwarning("Talla", "Debes seleccionar una talla.")
            return

        talla = int(self.talla_seleccionada.get())
        stock = producto.colores[color].get(talla, 0)

        if stock <= 0:
            messagebox.showerror("TALLA AGOTADA", "La talla seleccionada no está disponible.")
            self.btn_add_carrito.config(state="disabled")
            return

        for w in self.frame_cantidad.winfo_children():
            w.destroy()

        tk.Label(self.frame_cantidad, text=f"Cantidad (Stock: {stock})",
                 font=FONT_SUBTITLE, bg=BG).pack()

        self.cantidad_seleccionada.set(1)
        tk.Spinbox(self.frame_cantidad, from_=1, to=stock,
                   textvariable=self.cantidad_seleccionada,
                   width=5, font=("Arial", 12)).pack(pady=5)

        tk.Button(self.frame_cantidad, text="Validar Cantidad",
                  command=self.validar_cantidad,
                  bg=BLUE, fg="white", **BTN_STYLE).pack(pady=10)

    def validar_cantidad(self):
        producto = self.producto_seleccionado
        color = self.color_seleccionado.get()
        talla = int(self.talla_seleccionada.get())
        stock = producto.colores[color][talla]
        cantidad = self.cantidad_seleccionada.get()

        if cantidad > stock:
            messagebox.showerror("ERROR", "Cantidad supera el stock disponible.")
            self.btn_add_carrito.config(state="disabled")
        else:
            messagebox.showinfo("Cantidad válida", "Cantidad válida. Puedes agregar al carrito.")
            self.btn_add_carrito.config(state="normal")

    # ==========================
    # AÑADIR AL CARRITO
    # ==========================
    def agregar_al_carrito(self):
        producto = self.producto_seleccionado
        color = self.color_seleccionado.get()
        talla = int(self.talla_seleccionada.get())
        cantidad = self.cantidad_seleccionada.get()

        stock = producto.colores[color][talla]

        if cantidad > stock:
            messagebox.showerror("ERROR", "Cantidad supera stock.")
            return

        for item in self.carrito:
            if item.producto.id == producto.id and item.color == color and item.talla == talla:
                if item.cantidad + cantidad > stock:
                    messagebox.showerror("ERROR", "No puedes agregar más porque supera el stock.")
                    return
                item.cantidad += cantidad
                messagebox.showinfo("Carrito", "Producto existe: se aumentó la cantidad.")
                self.mostrar_carrito()
                return

        self.carrito.append(ItemCarrito(producto, color, talla, cantidad))
        messagebox.showinfo("Carrito", "Producto agregado al carrito.")
        self.mostrar_carrito()

    # ==========================
    # CARRITO
    # ==========================
    def mostrar_carrito(self):
        self.limpiar()

        tk.Label(self.contenedor, text="CARRITO DE COMPRAS",
                 font=FONT_TITLE, bg=BG).pack(pady=20)

        if not self.carrito:
            tk.Label(self.contenedor, text="CARRITO VACÍO ❌",
                     font=FONT_SUBTITLE, bg=BG).pack(pady=20)

            tk.Button(self.contenedor, text="Volver al catálogo",
                      command=self.mostrar_catalogo,
                      bg=BLUE, fg="white", **BTN_STYLE).pack(pady=10)
            return

        subtotal = 0

        for item in self.carrito:
            subtotal += item.producto.precio * item.cantidad

            card = tk.Frame(self.contenedor, bg=WHITE,
                            highlightbackground=GRAY_LIGHT,
                            highlightthickness=1)
            card.pack(fill=tk.X, padx=40, pady=10)

            tk.Label(card, text=item.producto.nombre,
                     font=("Arial", 13, "bold"),
                     bg=WHITE).pack(anchor="w", padx=15, pady=5)

            tk.Label(card, text=f"Color: {item.color} | Talla: {item.talla} | Cantidad: {item.cantidad}",
                     font=FONT_TEXT,
                     bg=WHITE).pack(anchor="w", padx=15)

        envio = 15
        impuestos = subtotal * 0.10
        total = subtotal + envio + impuestos

        resumen = tk.Frame(self.contenedor, bg=GRAY_LIGHT)
        resumen.pack(fill=tk.X, padx=40, pady=20)

        tk.Label(resumen, text=f"Subtotal: ${subtotal:.2f}",
                 bg=GRAY_LIGHT, font=FONT_TEXT).pack(anchor="w", padx=15, pady=3)

        tk.Label(resumen, text=f"Envío: ${envio:.2f}",
                 bg=GRAY_LIGHT, font=FONT_TEXT).pack(anchor="w", padx=15, pady=3)

        tk.Label(resumen, text=f"Impuestos: ${impuestos:.2f}",
                 bg=GRAY_LIGHT, font=FONT_TEXT).pack(anchor="w", padx=15, pady=3)

        tk.Label(resumen, text=f"TOTAL: ${total:.2f}",
                 bg=GRAY_LIGHT, font=("Arial", 14, "bold")).pack(anchor="w", padx=15, pady=10)

        tk.Button(self.contenedor, text="VACIAR CARRITO",
                  command=self.vaciar_carrito,
                  bg=RED, fg="white", **BTN_STYLE).pack(pady=10)

    def vaciar_carrito(self):
        self.carrito.clear()
        messagebox.showinfo("Carrito", "Carrito vacío.")
        self.mostrar_carrito()


# ==========================
# EJECUCIÓN
# ==========================
if __name__ == "__main__":
    root = tk.Tk()
    app = TiendaZapatosApp(root)
    root.mainloop()
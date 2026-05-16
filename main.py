# main.py
import tkinter as tk
from app import TiendaZapatosApp


if __name__ == "__main__":
    root = tk.Tk()
    app = TiendaZapatosApp(root)
    root.mainloop()
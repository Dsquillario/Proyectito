import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox
import configparser
import os

CONFIG_FILE = "config.ini"

def cargar_config():
    config = configparser.ConfigParser()

    if not os.path.exists(CONFIG_FILE):
        config["APP"] = {
            "default_log": "",
            "window_width": "800",
            "window_height": "500"
        }
        with open(CONFIG_FILE, "w") as f:
            config.write(f)
    else:
        config.read(CONFIG_FILE)

    return config


def guardar_config():
    with open(CONFIG_FILE, "w") as f:
        config.write(f)


def abrir_archivo():
    archivo = filedialog.askopenfilename(
        title="Abrir archivo de log",
        filetypes=[("Archivos de log", "*.log *.txt"), ("Todos los archivos", "*.*")]
    )
    if archivo:
        try:
            with open(archivo, "r", encoding="utf-8", errors="ignore") as f:
                contenido = f.read()

            text_area.delete("1.0", tk.END)
            text_area.insert(tk.END, contenido)

            global contenido_original
            contenido_original = contenido

            config["APP"]["default_log"] = archivo
            guardar_config()

        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el archivo:\n{e}")


def buscar():
    palabra = entrada_busqueda.get().strip()
    if palabra == "" or contenido_original == "":
        return

    lineas = contenido_original.splitlines()
    filtrado = [linea for linea in lineas if palabra.lower() in linea.lower()]

    text_area.delete("1.0", tk.END)
    text_area.insert(tk.END, "\n".join(filtrado))


def limpiar():
    text_area.delete("1.0", tk.END)
    text_area.insert(tk.END, contenido_original)


# ---------------- INICIO APP ----------------

config = cargar_config()
contenido_original = ""

ventana = tk.Tk()
ventana.title("Visor Simple de Logs Apache")

ancho = int(config["APP"].get("window_width", 800))
alto = int(config["APP"].get("window_height", 500))
ventana.geometry(f"{ancho}x{alto}")

frame = tk.Frame(ventana)
frame.pack(fill="x", padx=5, pady=5)

tk.Button(frame, text="Abrir log", command=abrir_archivo).pack(side="left", padx=5)
tk.Label(frame, text="Buscar:").pack(side="left", padx=5)

entrada_busqueda = tk.Entry(frame, width=30)
entrada_busqueda.pack(side="left")

tk.Button(frame, text="Filtrar", command=buscar).pack(side="left", padx=5)
tk.Button(frame, text="Limpiar", command=limpiar).pack(side="left", padx=5)

text_area = scrolledtext.ScrolledText(ventana, wrap="none")
text_area.pack(fill="both", expand=True)

default_log = config["APP"]["default_log"]
if default_log and os.path.exists(default_log):
    with open(default_log, "r", encoding="utf-8", errors="ignore") as f:
        contenido_original = f.read()
    text_area.insert(tk.END, contenido_original)

ventana.mainloop()

import pymysql
import tkinter as tk
from tkinter import messagebox, filedialog
import os
import shutil
from datetime import datetime


# =============================
# CONEXIÓN
# =============================
conexion = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="lava_soft"
)

# =============================
# FUNCIONES
# =============================

def subir_foto():
    id_servicio = entry_servicio.get().strip()

    if not id_servicio:
        messagebox.showwarning("Error", "ID del servicio obligatorio")
        return

    archivo = filedialog.askopenfilename(
        filetypes=[("Imágenes", "*.jpg *.png *.jpeg")]
    )

    if not archivo:
        return

    carpeta = "imagenes_servicios"
    os.makedirs(carpeta, exist_ok=True)

    nombre_archivo = f"{id_servicio}_{datetime.now().strftime('%Y%m%d%H%M%S')}.jpg"
    ruta_destino = os.path.join(carpeta, nombre_archivo)

    shutil.copy(archivo, ruta_destino)

    cursor = conexion.cursor()
    sql = """
        INSERT INTO foto_servicio
        (id_servicio, ruta_foto, fecha_registro)
        VALUES (%s, %s, NOW())
    """
    cursor.execute(sql, (id_servicio, ruta_destino))
    conexion.commit()

    messagebox.showinfo("Éxito", "Foto registrada correctamente")


def consultar_fotos():
    id_servicio = entry_servicio.get().strip()

    if not id_servicio:
        messagebox.showwarning("Error", "ID del servicio obligatorio")
        return

    cursor = conexion.cursor()
    cursor.execute("""
        SELECT id_foto_servicio, ruta_foto, fecha_registro
        FROM foto_servicio
        WHERE id_servicio = %s
    """, (id_servicio,))

    text_resultado.delete("1.0", tk.END)
    for fila in cursor.fetchall():
        text_resultado.insert(
            tk.END,
            f"ID Foto: {fila[0]} | Ruta: {fila[1]} | Fecha: {fila[2]}\n"
        )

# =============================
# INTERFAZ
# =============================

ventana = tk.Tk()
ventana.title("Fotos del Servicio")
ventana.geometry("650x420")

tk.Label(ventana, text="ID del Servicio").pack(pady=5)
entry_servicio = tk.Entry(ventana)
entry_servicio.pack()

tk.Button(
    ventana,
    text="SUBIR FOTO",
    command=subir_foto,
    bg="#0A3871",
    fg="white",
    width=20
).pack(pady=5)

tk.Button(
    ventana,
    text="VER FOTOS",
    command=consultar_fotos,
    bg="#1E8449",
    fg="white",
    width=20
).pack(pady=5)

text_resultado = tk.Text(ventana, height=12, width=75)
text_resultado.pack(pady=10)

ventana.mainloop()

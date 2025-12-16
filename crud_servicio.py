import pymysql
import tkinter as tk
from tkinter import messagebox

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
# FUNCIONES CRUD SERVICIO
# =============================

def crear_servicio():
    nombre = entry_nombre.get().strip()
    precio = entry_precio.get().strip()
    descripcion = entry_descripcion.get().strip()
    estado = combo_estado.get()

    if not nombre or not precio:
        messagebox.showwarning("Error", "Nombre y precio son obligatorios")
        return

    try:
        precio = float(precio)
    except ValueError:
        messagebox.showwarning("Error", "El precio debe ser numérico")
        return

    cursor = conexion.cursor()
    sql = """
        INSERT INTO servicio (nombre_servicio, precio, descripcion, estado_servicio)
        VALUES (%s, %s, %s, %s)
    """
    cursor.execute(sql, (nombre, precio, descripcion, estado))
    conexion.commit()
    messagebox.showinfo("Éxito", "Servicio registrado")

def consultar_servicios():
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT id_servicio, nombre_servicio, precio, estado_servicio
        FROM servicio
    """)

    text_resultado.delete("1.0", tk.END)
    for fila in cursor.fetchall():
        text_resultado.insert(tk.END, f"{fila}\n")

def actualizar_servicio():
    id_servicio = entry_id.get().strip()
    precio = entry_precio.get().strip()
    estado = combo_estado.get()

    if not id_servicio:
        messagebox.showwarning("Error", "ID servicio obligatorio")
        return

    cursor = conexion.cursor()
    sql = """
        UPDATE servicio
        SET precio=%s, estado_servicio=%s
        WHERE id_servicio=%s
    """
    cursor.execute(sql, (precio, estado, id_servicio))
    conexion.commit()
    messagebox.showinfo("Éxito", "Servicio actualizado")

def eliminar_servicio():
    id_servicio = entry_id.get().strip()

    if not id_servicio:
        messagebox.showwarning("Error", "ID servicio obligatorio")
        return

    cursor = conexion.cursor()
    cursor.execute("DELETE FROM servicio WHERE id_servicio=%s", (id_servicio,))
    conexion.commit()
    messagebox.showinfo("Éxito", "Servicio eliminado")

# =============================
# INTERFAZ
# =============================

ventana = tk.Tk()
ventana.title("Gestión de Servicios")
ventana.geometry("720x520")
ventana.config(bg="#F4F6F8")

frame = tk.Frame(ventana, bg="#F4F6F8")
frame.pack(pady=20)

tk.Label(frame, text="GESTIÓN DE SERVICIOS",
         font=("Arial", 16, "bold"),
         bg="#F4F6F8").grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(frame, text="ID Servicio", bg="#F4F6F8").grid(row=1, column=0, sticky="e")
entry_id = tk.Entry(frame)
entry_id.grid(row=1, column=1)

tk.Label(frame, text="Nombre Servicio", bg="#F4F6F8").grid(row=2, column=0, sticky="e")
entry_nombre = tk.Entry(frame)
entry_nombre.grid(row=2, column=1)

tk.Label(frame, text="Precio", bg="#F4F6F8").grid(row=3, column=0, sticky="e")
entry_precio = tk.Entry(frame)
entry_precio.grid(row=3, column=1)

tk.Label(frame, text="Descripción", bg="#F4F6F8").grid(row=4, column=0, sticky="e")
entry_descripcion = tk.Entry(frame)
entry_descripcion.grid(row=4, column=1)

tk.Label(frame, text="Estado", bg="#F4F6F8").grid(row=5, column=0, sticky="e")
combo_estado = tk.StringVar()
tk.OptionMenu(frame, combo_estado, "activo", "inactivo").grid(row=5, column=1)
combo_estado.set("activo")

# Botones
tk.Button(frame, text="GUARDAR", command=crear_servicio,
          bg="#0A3871", fg="white", width=15).grid(row=6, column=0, pady=10)

tk.Button(frame, text="ACTUALIZAR", command=actualizar_servicio,
          bg="#6C3483", fg="white", width=15).grid(row=6, column=1)

tk.Button(frame, text="ELIMINAR", command=eliminar_servicio,
          bg="#922B21", fg="white", width=15).grid(row=7, column=0)

tk.Button(frame, text="CONSULTAR", command=consultar_servicios,
          bg="#1E8449", fg="white", width=15).grid(row=7, column=1)

text_resultado = tk.Text(ventana, height=10, width=90)
text_resultado.pack(pady=15)

ventana.mainloop()

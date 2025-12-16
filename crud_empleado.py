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
# FUNCIONES CRUD EMPLEADO
# =============================

def crear_empleado():
    nombre = entry_nombre.get().strip()
    telefono = entry_telefono.get().strip()
    fecha_inicio = entry_fecha.get().strip()
    turno = combo_turno.get()
    id_usuario = entry_usuario.get().strip()

    if not nombre or not turno:
        messagebox.showwarning("Error", "Nombre y turno son obligatorios")
        return

    cursor = conexion.cursor()
    sql = """
        INSERT INTO empleado (nombre, telefono, fecha_inicio, turno, id_usuario)
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(sql, (nombre, telefono, fecha_inicio, turno, id_usuario))
    conexion.commit()
    messagebox.showinfo("Éxito", "Empleado registrado")

def consultar_empleados():
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT e.id_empleado, e.nombre, e.telefono, e.fecha_inicio,
               e.turno, u.nombre
        FROM empleado e
        LEFT JOIN usuario u ON e.id_usuario = u.id_usuario
    """)

    text_resultado.delete("1.0", tk.END)
    for fila in cursor.fetchall():
        text_resultado.insert(tk.END, f"{fila}\n")

def actualizar_empleado():
    id_empleado = entry_id.get().strip()
    telefono = entry_telefono.get().strip()
    turno = combo_turno.get()

    if not id_empleado:
        messagebox.showwarning("Error", "ID empleado obligatorio")
        return

    cursor = conexion.cursor()
    sql = """
        UPDATE empleado
        SET telefono=%s, turno=%s
        WHERE id_empleado=%s
    """
    cursor.execute(sql, (telefono, turno, id_empleado))
    conexion.commit()
    messagebox.showinfo("Éxito", "Empleado actualizado")

def eliminar_empleado():
    id_empleado = entry_id.get().strip()

    if not id_empleado:
        messagebox.showwarning("Error", "ID empleado obligatorio")
        return

    cursor = conexion.cursor()
    cursor.execute("DELETE FROM empleado WHERE id_empleado=%s", (id_empleado,))
    conexion.commit()
    messagebox.showinfo("Éxito", "Empleado eliminado")

# =============================
# INTERFAZ
# =============================

ventana = tk.Tk()
ventana.title("Gestión de Empleados")
ventana.geometry("720x520")
ventana.config(bg="#F4F6F8")

frame = tk.Frame(ventana, bg="#F4F6F8")
frame.pack(pady=20)

tk.Label(frame, text="GESTIÓN DE EMPLEADOS",
         font=("Arial", 16, "bold"),
         bg="#F4F6F8").grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(frame, text="ID Empleado", bg="#F4F6F8").grid(row=1, column=0, sticky="e")
entry_id = tk.Entry(frame)
entry_id.grid(row=1, column=1)

tk.Label(frame, text="Nombre", bg="#F4F6F8").grid(row=2, column=0, sticky="e")
entry_nombre = tk.Entry(frame)
entry_nombre.grid(row=2, column=1)

tk.Label(frame, text="Teléfono", bg="#F4F6F8").grid(row=3, column=0, sticky="e")
entry_telefono = tk.Entry(frame)
entry_telefono.grid(row=3, column=1)

tk.Label(frame, text="Fecha inicio (YYYY-MM-DD)", bg="#F4F6F8").grid(row=4, column=0, sticky="e")
entry_fecha = tk.Entry(frame)
entry_fecha.grid(row=4, column=1)

tk.Label(frame, text="Turno", bg="#F4F6F8").grid(row=5, column=0, sticky="e")
combo_turno = tk.StringVar()
tk.OptionMenu(frame, combo_turno, "AM", "PM").grid(row=5, column=1)
combo_turno.set("AM")

tk.Label(frame, text="ID Usuario", bg="#F4F6F8").grid(row=6, column=0, sticky="e")
entry_usuario = tk.Entry(frame)
entry_usuario.grid(row=6, column=1)

# Botones
tk.Button(frame, text="GUARDAR", command=crear_empleado,
          bg="#0A3871", fg="white", width=15).grid(row=7, column=0, pady=10)

tk.Button(frame, text="ACTUALIZAR", command=actualizar_empleado,
          bg="#6C3483", fg="white", width=15).grid(row=7, column=1)

tk.Button(frame, text="ELIMINAR", command=eliminar_empleado,
          bg="#922B21", fg="white", width=15).grid(row=8, column=0)

tk.Button(frame, text="CONSULTAR", command=consultar_empleados,
          bg="#1E8449", fg="white", width=15).grid(row=8, column=1)

text_resultado = tk.Text(ventana, height=10, width=90)
text_resultado.pack(pady=15)

ventana.mainloop()

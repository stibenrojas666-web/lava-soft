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
# FUNCIONES CRUD AGENDA
# =============================

def crear_agenda():
    fecha = entry_fecha.get().strip()
    hora = entry_hora.get().strip()
    estado = combo_estado.get()
    id_vehiculo = entry_vehiculo.get().strip()
    id_servicio = entry_servicio.get().strip()
    id_empleado = entry_empleado.get().strip()

    if not fecha or not hora or not id_vehiculo or not id_servicio or not id_empleado:
        messagebox.showwarning("Error", "Todos los campos son obligatorios")
        return

    cursor = conexion.cursor()
    sql = """
        INSERT INTO agenda (fecha, hora, estado, id_vehiculo, id_servicio, id_empleado)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    cursor.execute(sql, (fecha, hora, estado, id_vehiculo, id_servicio, id_empleado))
    conexion.commit()
    messagebox.showinfo("Éxito", "Agenda creada")

def consultar_agenda():
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT a.id_agenda, a.fecha, a.hora, a.estado,
               v.placa, s.nombre_servicio, e.nombre
        FROM agenda a
        JOIN vehiculo v ON a.id_vehiculo = v.id_vehiculo
        JOIN servicio s ON a.id_servicio = s.id_servicio
        JOIN empleado e ON a.id_empleado = e.id_empleado
        ORDER BY a.fecha, a.hora
    """)

    text_resultado.delete("1.0", tk.END)
    for fila in cursor.fetchall():
        text_resultado.insert(tk.END, f"{fila}\n")

def actualizar_agenda():
    id_agenda = entry_id.get().strip()
    estado = combo_estado.get()

    if not id_agenda:
        messagebox.showwarning("Error", "ID agenda obligatorio")
        return

    cursor = conexion.cursor()
    sql = "UPDATE agenda SET estado=%s WHERE id_agenda=%s"
    cursor.execute(sql, (estado, id_agenda))
    conexion.commit()
    messagebox.showinfo("Éxito", "Agenda actualizada")

def eliminar_agenda():
    id_agenda = entry_id.get().strip()

    if not id_agenda:
        messagebox.showwarning("Error", "ID agenda obligatorio")
        return

    cursor = conexion.cursor()
    cursor.execute("DELETE FROM agenda WHERE id_agenda=%s", (id_agenda,))
    conexion.commit()
    messagebox.showinfo("Éxito", "Agenda eliminada")

# =============================
# INTERFAZ
# =============================

ventana = tk.Tk()
ventana.title("Gestión de Agenda")
ventana.geometry("760x560")
ventana.config(bg="#F4F6F8")

frame = tk.Frame(ventana, bg="#F4F6F8")
frame.pack(pady=20)

tk.Label(frame, text="GESTIÓN DE AGENDA",
         font=("Arial", 16, "bold"),
         bg="#F4F6F8").grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(frame, text="ID Agenda", bg="#F4F6F8").grid(row=1, column=0, sticky="e")
entry_id = tk.Entry(frame); entry_id.grid(row=1, column=1)

tk.Label(frame, text="Fecha (YYYY-MM-DD)", bg="#F4F6F8").grid(row=2, column=0, sticky="e")
entry_fecha = tk.Entry(frame); entry_fecha.grid(row=2, column=1)

tk.Label(frame, text="Hora (HH:MM)", bg="#F4F6F8").grid(row=3, column=0, sticky="e")
entry_hora = tk.Entry(frame); entry_hora.grid(row=3, column=1)

tk.Label(frame, text="Estado", bg="#F4F6F8").grid(row=4, column=0, sticky="e")
combo_estado = tk.StringVar()
tk.OptionMenu(frame, combo_estado, "pendiente", "en_proceso", "finalizado").grid(row=4, column=1)
combo_estado.set("pendiente")

tk.Label(frame, text="ID Vehículo", bg="#F4F6F8").grid(row=5, column=0, sticky="e")
entry_vehiculo = tk.Entry(frame); entry_vehiculo.grid(row=5, column=1)

tk.Label(frame, text="ID Servicio", bg="#F4F6F8").grid(row=6, column=0, sticky="e")
entry_servicio = tk.Entry(frame); entry_servicio.grid(row=6, column=1)

tk.Label(frame, text="ID Empleado", bg="#F4F6F8").grid(row=7, column=0, sticky="e")
entry_empleado = tk.Entry(frame); entry_empleado.grid(row=7, column=1)

# Botones
tk.Button(frame, text="GUARDAR", command=crear_agenda,
          bg="#0A3871", fg="white", width=15).grid(row=8, column=0, pady=10)
tk.Button(frame, text="ACTUALIZAR", command=actualizar_agenda,
          bg="#6C3483", fg="white", width=15).grid(row=8, column=1)
tk.Button(frame, text="ELIMINAR", command=eliminar_agenda,
          bg="#922B21", fg="white", width=15).grid(row=9, column=0)
tk.Button(frame, text="CONSULTAR", command=consultar_agenda,
          bg="#1E8449", fg="white", width=15).grid(row=9, column=1)

text_resultado = tk.Text(ventana, height=10, width=95)
text_resultado.pack(pady=15)

ventana.mainloop()

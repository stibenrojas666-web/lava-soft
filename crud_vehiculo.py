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
# FUNCIONES CRUD VEHÍCULO
# =============================

def crear_vehiculo():
    placa = entry_placa.get().strip()
    marca = entry_marca.get().strip()
    modelo = entry_modelo.get().strip()
    color = entry_color.get().strip()
    id_cliente = entry_cliente.get().strip()

    if not placa or not id_cliente:
        messagebox.showwarning("Error", "Placa e ID cliente son obligatorios")
        return

    cursor = conexion.cursor()
    sql = """
        INSERT INTO vehiculo (placa, marca, modelo, color, id_cliente)
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(sql, (placa, marca, modelo, color, id_cliente))
    conexion.commit()
    messagebox.showinfo("Éxito", "Vehículo registrado")

def consultar_vehiculos():
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT id_vehiculo, placa, marca, modelo, color, id_cliente
        FROM vehiculo
    """)

    text_resultado.delete("1.0", tk.END)
    for fila in cursor.fetchall():
        text_resultado.insert(tk.END, f"{fila}\n")

def actualizar_vehiculo():
    id_vehiculo = entry_id.get().strip()
    marca = entry_marca.get().strip()
    modelo = entry_modelo.get().strip()
    color = entry_color.get().strip()

    if not id_vehiculo:
        messagebox.showwarning("Error", "ID vehículo obligatorio")
        return

    cursor = conexion.cursor()
    sql = """
        UPDATE vehiculo
        SET marca=%s, modelo=%s, color=%s
        WHERE id_vehiculo=%s
    """
    cursor.execute(sql, (marca, modelo, color, id_vehiculo))
    conexion.commit()
    messagebox.showinfo("Éxito", "Vehículo actualizado")

def eliminar_vehiculo():
    id_vehiculo = entry_id.get().strip()

    if not id_vehiculo:
        messagebox.showwarning("Error", "ID vehículo obligatorio")
        return

    cursor = conexion.cursor()
    cursor.execute("DELETE FROM vehiculo WHERE id_vehiculo=%s", (id_vehiculo,))
    conexion.commit()
    messagebox.showinfo("Éxito", "Vehículo eliminado")

# =============================
# INTERFAZ
# =============================

ventana = tk.Tk()
ventana.title("Gestión de Vehículos")
ventana.geometry("720x520")
ventana.config(bg="#F4F6F8")

frame = tk.Frame(ventana, bg="#F4F6F8")
frame.pack(pady=20)

tk.Label(frame, text="GESTIÓN DE VEHÍCULOS", font=("Arial", 16, "bold"), bg="#F4F6F8")\
    .grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(frame, text="ID Vehículo", bg="#F4F6F8").grid(row=1, column=0, sticky="e")
entry_id = tk.Entry(frame)
entry_id.grid(row=1, column=1)

tk.Label(frame, text="Placa", bg="#F4F6F8").grid(row=2, column=0, sticky="e")
entry_placa = tk.Entry(frame)
entry_placa.grid(row=2, column=1)

tk.Label(frame, text="Marca", bg="#F4F6F8").grid(row=3, column=0, sticky="e")
entry_marca = tk.Entry(frame)
entry_marca.grid(row=3, column=1)

tk.Label(frame, text="Modelo", bg="#F4F6F8").grid(row=4, column=0, sticky="e")
entry_modelo = tk.Entry(frame)
entry_modelo.grid(row=4, column=1)

tk.Label(frame, text="Color", bg="#F4F6F8").grid(row=5, column=0, sticky="e")
entry_color = tk.Entry(frame)
entry_color.grid(row=5, column=1)

tk.Label(frame, text="ID Cliente", bg="#F4F6F8").grid(row=6, column=0, sticky="e")
entry_cliente = tk.Entry(frame)
entry_cliente.grid(row=6, column=1)

# Botones
tk.Button(frame, text="GUARDAR", command=crear_vehiculo,
          bg="#0A3871", fg="white", width=15).grid(row=7, column=0, pady=10)

tk.Button(frame, text="ACTUALIZAR", command=actualizar_vehiculo,
          bg="#6C3483", fg="white", width=15).grid(row=7, column=1)

tk.Button(frame, text="ELIMINAR", command=eliminar_vehiculo,
          bg="#922B21", fg="white", width=15).grid(row=8, column=0)

tk.Button(frame, text="CONSULTAR", command=consultar_vehiculos,
          bg="#1E8449", fg="white", width=15).grid(row=8, column=1)

text_resultado = tk.Text(ventana, height=10, width=90)
text_resultado.pack(pady=15)

ventana.mainloop()

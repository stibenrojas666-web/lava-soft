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
# FUNCIONES CRUD CLIENTE
# =============================

def crear_cliente():
    nombre = entry_nombre.get().strip()
    telefono = entry_telefono.get().strip()
    correo = entry_correo.get().strip()
    identificacion = entry_identificacion.get().strip()

    if not nombre:
        messagebox.showwarning("Error", "El nombre es obligatorio")
        return

    cursor = conexion.cursor()
    sql = """
        INSERT INTO cliente (nombre, telefono, correo, identificacion)
        VALUES (%s, %s, %s, %s)
    """
    cursor.execute(sql, (nombre, telefono, correo, identificacion))
    conexion.commit()
    messagebox.showinfo("Éxito", "Cliente registrado")

def consultar_clientes():
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM cliente")

    text_resultado.delete("1.0", tk.END)
    for fila in cursor.fetchall():
        text_resultado.insert(tk.END, f"{fila}\n")

def actualizar_cliente():
    id_cliente = entry_id.get().strip()
    nombre = entry_nombre.get().strip()
    telefono = entry_telefono.get().strip()
    correo = entry_correo.get().strip()

    if not id_cliente:
        messagebox.showwarning("Error", "ID cliente obligatorio")
        return

    cursor = conexion.cursor()
    sql = """
        UPDATE cliente
        SET nombre=%s, telefono=%s, correo=%s
        WHERE id_cliente=%s
    """
    cursor.execute(sql, (nombre, telefono, correo, id_cliente))
    conexion.commit()
    messagebox.showinfo("Éxito", "Cliente actualizado")

def eliminar_cliente():
    id_cliente = entry_id.get().strip()

    if not id_cliente:
        messagebox.showwarning("Error", "ID cliente obligatorio")
        return

    cursor = conexion.cursor()
    cursor.execute("DELETE FROM cliente WHERE id_cliente=%s", (id_cliente,))
    conexion.commit()
    messagebox.showinfo("Éxito", "Cliente eliminado")

# =============================
# INTERFAZ
# =============================

ventana = tk.Tk()
ventana.title("Gestión de Clientes")
ventana.geometry("700x500")
ventana.config(bg="#F4F6F8")

frame = tk.Frame(ventana, bg="#F4F6F8")
frame.pack(pady=20)

tk.Label(frame, text="GESTIÓN DE CLIENTES", font=("Arial", 16, "bold"), bg="#F4F6F8").grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(frame, text="ID Cliente", bg="#F4F6F8").grid(row=1, column=0, sticky="e")
entry_id = tk.Entry(frame)
entry_id.grid(row=1, column=1)

tk.Label(frame, text="Nombre", bg="#F4F6F8").grid(row=2, column=0, sticky="e")
entry_nombre = tk.Entry(frame)
entry_nombre.grid(row=2, column=1)

tk.Label(frame, text="Teléfono", bg="#F4F6F8").grid(row=3, column=0, sticky="e")
entry_telefono = tk.Entry(frame)
entry_telefono.grid(row=3, column=1)

tk.Label(frame, text="Correo", bg="#F4F6F8").grid(row=4, column=0, sticky="e")
entry_correo = tk.Entry(frame)
entry_correo.grid(row=4, column=1)

tk.Label(frame, text="Identificación", bg="#F4F6F8").grid(row=5, column=0, sticky="e")
entry_identificacion = tk.Entry(frame)
entry_identificacion.grid(row=5, column=1)

# Botones
tk.Button(frame, text="GUARDAR", command=crear_cliente, bg="#0A3871", fg="white", width=15).grid(row=6, column=0, pady=10)
tk.Button(frame, text="ACTUALIZAR", command=actualizar_cliente, bg="#6C3483", fg="white", width=15).grid(row=6, column=1)

tk.Button(frame, text="ELIMINAR", command=eliminar_cliente, bg="#922B21", fg="white", width=15).grid(row=7, column=0)
tk.Button(frame, text="CONSULTAR", command=consultar_clientes, bg="#1E8449", fg="white", width=15).grid(row=7, column=1)

# Resultado
text_resultado = tk.Text(ventana, height=10, width=85)
text_resultado.pack(pady=15)

ventana.mainloop()

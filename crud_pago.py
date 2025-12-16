import pymysql
import tkinter as tk
from tkinter import messagebox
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
# FUNCIONES CRUD PAGO
# =============================

def crear_pago():
    monto = entry_monto.get().strip()
    metodo = combo_metodo.get()
    estado = combo_estado.get()
    id_sr = entry_sr.get().strip()

    if not monto or not id_sr:
        messagebox.showwarning("Error", "Monto e ID servicio realizado son obligatorios")
        return

    try:
        monto = float(monto)
    except ValueError:
        messagebox.showwarning("Error", "El monto debe ser numérico")
        return

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor = conexion.cursor()
    sql = """
        INSERT INTO pago (monto, fecha_pago, metodo_pago, estado_pago, id_servicio_realizado)
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(sql, (monto, fecha, metodo, estado, id_sr))
    conexion.commit()
    messagebox.showinfo("Éxito", "Pago registrado")

def consultar_pagos():
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT p.id_pago, p.monto, p.fecha_pago, p.metodo_pago, p.estado_pago,
               sr.id_servicio_realizado
        FROM pago p
        JOIN servicio_realizado sr
          ON p.id_servicio_realizado = sr.id_servicio_realizado
        ORDER BY p.fecha_pago DESC
    """)

    text_resultado.delete("1.0", tk.END)
    for fila in cursor.fetchall():
        text_resultado.insert(tk.END, f"{fila}\n")

def actualizar_pago():
    id_pago = entry_id.get().strip()
    estado = combo_estado.get()

    if not id_pago:
        messagebox.showwarning("Error", "ID pago obligatorio")
        return

    cursor = conexion.cursor()
    cursor.execute(
        "UPDATE pago SET estado_pago=%s WHERE id_pago=%s",
        (estado, id_pago)
    )
    conexion.commit()
    messagebox.showinfo("Éxito", "Pago actualizado")

def eliminar_pago():
    id_pago = entry_id.get().strip()

    if not id_pago:
        messagebox.showwarning("Error", "ID pago obligatorio")
        return

    cursor = conexion.cursor()
    cursor.execute("DELETE FROM pago WHERE id_pago=%s", (id_pago,))
    conexion.commit()
    messagebox.showinfo("Éxito", "Pago eliminado")

# =============================
# INTERFAZ
# =============================

ventana = tk.Tk()
ventana.title("Gestión de Pagos")
ventana.geometry("760x560")
ventana.config(bg="#F4F6F8")

frame = tk.Frame(ventana, bg="#F4F6F8")
frame.pack(pady=20)

tk.Label(frame, text="GESTIÓN DE PAGOS",
         font=("Arial", 16, "bold"),
         bg="#F4F6F8").grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(frame, text="ID Pago", bg="#F4F6F8").grid(row=1, column=0, sticky="e")
entry_id = tk.Entry(frame); entry_id.grid(row=1, column=1)

tk.Label(frame, text="Monto", bg="#F4F6F8").grid(row=2, column=0, sticky="e")
entry_monto = tk.Entry(frame); entry_monto.grid(row=2, column=1)

tk.Label(frame, text="Método", bg="#F4F6F8").grid(row=3, column=0, sticky="e")
combo_metodo = tk.StringVar()
tk.OptionMenu(frame, combo_metodo, "efectivo", "transferencia", "tarjeta").grid(row=3, column=1)
combo_metodo.set("efectivo")

tk.Label(frame, text="Estado", bg="#F4F6F8").grid(row=4, column=0, sticky="e")
combo_estado = tk.StringVar()
tk.OptionMenu(frame, combo_estado, "pendiente", "pagado").grid(row=4, column=1)
combo_estado.set("pagado")

tk.Label(frame, text="ID Servicio Realizado", bg="#F4F6F8").grid(row=5, column=0, sticky="e")
entry_sr = tk.Entry(frame); entry_sr.grid(row=5, column=1)

# Botones
tk.Button(frame, text="GUARDAR", command=crear_pago,
          bg="#0A3871", fg="white", width=15).grid(row=6, column=0, pady=10)

tk.Button(frame, text="ACTUALIZAR", command=actualizar_pago,
          bg="#6C3483", fg="white", width=15).grid(row=6, column=1)

tk.Button(frame, text="ELIMINAR", command=eliminar_pago,
          bg="#922B21", fg="white", width=15).grid(row=7, column=0)

tk.Button(frame, text="CONSULTAR", command=consultar_pagos,
          bg="#1E8449", fg="white", width=15).grid(row=7, column=1)

text_resultado = tk.Text(ventana, height=10, width=95)
text_resultado.pack(pady=15)

ventana.mainloop()

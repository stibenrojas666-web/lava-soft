import pymysql
import tkinter as tk
from tkinter import messagebox
import os
from crud_fotto_serv import abrir_crud_fotto_serv  # Importamos la función directamente desde el archivo

# ==============================
# CONEXIÓN A BASE DE DATOS
# ==============================
conexion = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="lava_soft"
)

# ==============================
# ABRIR MÓDULO FOTO (USANDO Toplevel)
# ==============================
def abrir_modulo_foto():
    # Crear una nueva ventana para el CRUD de fotos
    ventana_foto = tk.Toplevel(ventana)
    ventana_foto.title("Subir Foto")
    ventana_foto.geometry("760x560")
    
    # Llamar a la función que gestiona el CRUD de fotos (esto debe estar en el archivo crud_fotto_serv)
    abrir_crud_fotto_serv(ventana_foto)  # Llamamos a la función con la ventana como argumento

# ==============================
# FUNCIONES CRUD SERVICIO REALIZADO
# ==============================
def crear_servicio_realizado():
    hora_inicio = entry_inicio.get().strip()
    hora_fin = entry_fin.get().strip()
    observaciones = entry_obs.get().strip()
    saldo = entry_saldo.get().strip()
    id_agenda = entry_agenda.get().strip()

    if not saldo or not id_agenda:
        messagebox.showwarning("Error", "Saldo e ID Agenda son obligatorios")
        return

    cursor = conexion.cursor()
    sql = """
        INSERT INTO servicio_realizado
        (hora_inicio, hora_fin, observaciones, saldo_final, id_agenda)
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(sql, (hora_inicio, hora_fin, observaciones, saldo, id_agenda))
    conexion.commit()
    messagebox.showinfo("Éxito", "Servicio realizado registrado")

def consultar_servicios_realizados():
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT sr.id_servicio_realizado,
               a.fecha,
               sr.hora_inicio,
               sr.hora_fin,
               sr.saldo_final
        FROM servicio_realizado sr
        JOIN agenda a ON sr.id_agenda = a.id_agenda
    """)

    text_resultado.delete("1.0", tk.END)
    for fila in cursor.fetchall():
        text_resultado.insert(tk.END, f"{fila}\n")

def actualizar_servicio_realizado():
    id_sr = entry_id.get().strip()
    observaciones = entry_obs.get().strip()
    saldo = entry_saldo.get().strip()

    if not id_sr:
        messagebox.showwarning("Error", "ID obligatorio")
        return

    cursor = conexion.cursor()
    sql = """
        UPDATE servicio_realizado
        SET observaciones=%s, saldo_final=%s
        WHERE id_servicio_realizado=%s
    """
    cursor.execute(sql, (observaciones, saldo, id_sr))
    conexion.commit()
    messagebox.showinfo("Éxito", "Servicio actualizado")

def eliminar_servicio_realizado():
    id_sr = entry_id.get().strip()

    if not id_sr:
        messagebox.showwarning("Error", "ID obligatorio")
        return

    cursor = conexion.cursor()
    cursor.execute(
        "DELETE FROM servicio_realizado WHERE id_servicio_realizado=%s",
        (id_sr,)
    )
    conexion.commit()
    messagebox.showinfo("Éxito", "Registro eliminado")

# ==============================
# INTERFAZ
# ==============================
ventana = tk.Tk()
ventana.title("Servicio Realizado")
ventana.geometry("760x560")
ventana.config(bg="#F4F6F8")

frame = tk.Frame(ventana, bg="#F4F6F8")
frame.pack(pady=20)

tk.Label(
    frame,
    text="SERVICIO REALIZADO",
    font=("Arial", 16, "bold"),
    bg="#F4F6F8"
).grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(frame, text="ID Registro", bg="#F4F6F8").grid(row=1, column=0, sticky="e")
entry_id = tk.Entry(frame)
entry_id.grid(row=1, column=1)

tk.Label(frame, text="Hora inicio", bg="#F4F6F8").grid(row=2, column=0, sticky="e")
entry_inicio = tk.Entry(frame)
entry_inicio.grid(row=2, column=1)

tk.Label(frame, text="Hora fin", bg="#F4F6F8").grid(row=3, column=0, sticky="e")
entry_fin = tk.Entry(frame)
entry_fin.grid(row=3, column=1)

tk.Label(frame, text="Observaciones", bg="#F4F6F8").grid(row=4, column=0, sticky="e")
entry_obs = tk.Entry(frame)
entry_obs.grid(row=4, column=1)

tk.Label(frame, text="Saldo final", bg="#F4F6F8").grid(row=5, column=0, sticky="e")
entry_saldo = tk.Entry(frame)
entry_saldo.grid(row=5, column=1)

tk.Label(frame, text="ID Agenda", bg="#F4F6F8").grid(row=6, column=0, sticky="e")
entry_agenda = tk.Entry(frame)
entry_agenda.grid(row=6, column=1)

# ==============================
# BOTONES CRUD
# ==============================
tk.Button(frame, text="GUARDAR", command=crear_servicio_realizado,
          bg="#0A3871", fg="white", width=15).grid(row=7, column=0, pady=10)

tk.Button(frame, text="ACTUALIZAR", command=actualizar_servicio_realizado,
          bg="#6C3483", fg="white", width=15).grid(row=7, column=1)

tk.Button(frame, text="ELIMINAR", command=eliminar_servicio_realizado,
          bg="#922B21", fg="white", width=15).grid(row=8, column=0)

tk.Button(frame, text="CONSULTAR", command=consultar_servicios_realizados,
          bg="#1E8449", fg="white", width=15).grid(row=8, column=1)

# ==============================
# BOTÓN ABRIR MÓDULO FOTO
# ==============================
tk.Button(
    frame,
    text="SUBIR FOTO",
    width=32,
    height=2,
    bg="#0A3871",
    fg="white",
    command=abrir_modulo_foto  # Abrimos el CRUD de fotos en una nueva ventana
).grid(row=9, column=0, columnspan=2, pady=15)

text_resultado = tk.Text(ventana, height=10, width=95)
text_resultado.pack(pady=15)

ventana.mainloop()

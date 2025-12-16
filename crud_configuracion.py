import pymysql
import tkinter as tk
from tkinter import messagebox

conexion = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="lava_soft"
)

def cargar_configuracion():
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM configuracion LIMIT 1")
    fila = cursor.fetchone()

    if fila:
        entry_nombre.delete(0, tk.END)
        entry_telefono.delete(0, tk.END)
        entry_correo.delete(0, tk.END)
        entry_direccion.delete(0, tk.END)

        entry_nombre.insert(0, fila[0])
        entry_telefono.insert(0, fila[1])
        entry_correo.insert(0, fila[2])
        entry_direccion.insert(0, fila[3])


def actualizar_configuracion():
    nombre = entry_nombre.get().strip()
    telefono = entry_telefono.get().strip()
    correo = entry_correo.get().strip()
    direccion = entry_direccion.get().strip()

    if not nombre:
        messagebox.showwarning("Error", "El nombre del lavadero es obligatorio")
        return

    cursor = conexion.cursor()
    sql = """
        UPDATE configuracion
        SET nombre_lavadero=%s,
            telefono=%s,
            correo=%s,
            direccion=%s
        LIMIT 1
    """
    cursor.execute(sql, (nombre, telefono, correo, direccion))
    conexion.commit()

    messagebox.showinfo("Éxito", "Configuración actualizada")

ventana = tk.Tk()
ventana.title("Configuración del sistema")
ventana.geometry("500x350")
ventana.config(bg="#F4F6F8")

frame = tk.Frame(ventana, bg="#F4F6F8")
frame.pack(pady=20)

tk.Label(frame, text="CONFIGURACIÓN GENERAL",
         font=("Arial", 14, "bold"),
         bg="#F4F6F8").grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(frame, text="Nombre del lavadero").grid(row=1, column=0, sticky="e")
entry_nombre = tk.Entry(frame, width=30)
entry_nombre.grid(row=1, column=1)

tk.Label(frame, text="Teléfono").grid(row=2, column=0, sticky="e")
entry_telefono = tk.Entry(frame, width=30)
entry_telefono.grid(row=2, column=1)

tk.Label(frame, text="Correo").grid(row=3, column=0, sticky="e")
entry_correo = tk.Entry(frame, width=30)
entry_correo.grid(row=3, column=1)

tk.Label(frame, text="Dirección").grid(row=4, column=0, sticky="e")
entry_direccion = tk.Entry(frame, width=30)
entry_direccion.grid(row=4, column=1)

tk.Button(frame, text="GUARDAR CAMBIOS",
          command=actualizar_configuracion,
          bg="#0A3871", fg="white", width=20).grid(row=5, column=1, pady=15)

cargar_configuracion()
ventana.mainloop()

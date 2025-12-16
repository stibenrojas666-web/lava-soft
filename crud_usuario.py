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
# FUNCIONES CRUD USUARIO
# =============================

def crear_usuario():
    nombre = entry_nombre.get().strip()
    correo = entry_correo.get().strip()
    contrasena = entry_contrasena.get().strip()
    telefono = entry_telefono.get().strip()
    rol = combo_rol.get()

    if not nombre or not correo or not contrasena:
        messagebox.showwarning("Error", "Nombre, correo y contraseña son obligatorios")
        return

    cursor = conexion.cursor()
    sql = """
        INSERT INTO usuario (nombre, correo, contrasena, telefono, id_rol)
        VALUES (%s, %s, %s, %s,
            (SELECT id_rol FROM rol WHERE nombre_rol=%s)
        )
    """
    cursor.execute(sql, (nombre, correo, contrasena, telefono, rol))
    conexion.commit()
    messagebox.showinfo("Éxito", "Usuario creado")

def consultar_usuarios():
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT u.id_usuario, u.nombre, u.correo, u.telefono, r.nombre_rol
        FROM usuario u
        JOIN rol r ON u.id_rol = r.id_rol
    """)

    text_resultado.delete("1.0", tk.END)
    for fila in cursor.fetchall():
        text_resultado.insert(tk.END, f"{fila}\n")

def actualizar_usuario():
    id_usuario = entry_id.get().strip()
    telefono = entry_telefono.get().strip()
    rol = combo_rol.get()

    if not id_usuario:
        messagebox.showwarning("Error", "ID usuario obligatorio")
        return

    cursor = conexion.cursor()
    sql = """
        UPDATE usuario
        SET telefono=%s,
            id_rol=(SELECT id_rol FROM rol WHERE nombre_rol=%s)
        WHERE id_usuario=%s
    """
    cursor.execute(sql, (telefono, rol, id_usuario))
    conexion.commit()
    messagebox.showinfo("Éxito", "Usuario actualizado")

def eliminar_usuario():
    id_usuario = entry_id.get().strip()

    if not id_usuario:
        messagebox.showwarning("Error", "ID usuario obligatorio")
        return

    cursor = conexion.cursor()
    cursor.execute("DELETE FROM usuario WHERE id_usuario=%s", (id_usuario,))
    conexion.commit()
    messagebox.showinfo("Éxito", "Usuario eliminado")

# =============================
# INTERFAZ
# =============================

ventana = tk.Tk()
ventana.title("Gestión de Usuarios")
ventana.geometry("720x520")
ventana.config(bg="#F4F6F8")

frame = tk.Frame(ventana, bg="#F4F6F8")
frame.pack(pady=20)

tk.Label(frame, text="GESTIÓN DE USUARIOS",
         font=("Arial", 16, "bold"),
         bg="#F4F6F8").grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(frame, text="ID Usuario", bg="#F4F6F8").grid(row=1, column=0, sticky="e")
entry_id = tk.Entry(frame)
entry_id.grid(row=1, column=1)

tk.Label(frame, text="Nombre", bg="#F4F6F8").grid(row=2, column=0, sticky="e")
entry_nombre = tk.Entry(frame)
entry_nombre.grid(row=2, column=1)

tk.Label(frame, text="Correo", bg="#F4F6F8").grid(row=3, column=0, sticky="e")
entry_correo = tk.Entry(frame)
entry_correo.grid(row=3, column=1)

tk.Label(frame, text="Contraseña", bg="#F4F6F8").grid(row=4, column=0, sticky="e")
entry_contrasena = tk.Entry(frame, show="*")
entry_contrasena.grid(row=4, column=1)

tk.Label(frame, text="Teléfono", bg="#F4F6F8").grid(row=5, column=0, sticky="e")
entry_telefono = tk.Entry(frame)
entry_telefono.grid(row=5, column=1)

tk.Label(frame, text="Rol", bg="#F4F6F8").grid(row=6, column=0, sticky="e")
combo_rol = tk.StringVar()
tk.OptionMenu(frame, combo_rol, "usuario", "administrador").grid(row=6, column=1)
combo_rol.set("usuario")

# Botones
tk.Button(frame, text="GUARDAR", command=crear_usuario,
          bg="#0A3871", fg="white", width=15).grid(row=7, column=0, pady=10)

tk.Button(frame, text="ACTUALIZAR", command=actualizar_usuario,
          bg="#6C3483", fg="white", width=15).grid(row=7, column=1)

tk.Button(frame, text="ELIMINAR", command=eliminar_usuario,
          bg="#922B21", fg="white", width=15).grid(row=8, column=0)

tk.Button(frame, text="CONSULTAR", command=consultar_usuarios,
          bg="#1E8449", fg="white", width=15).grid(row=8, column=1)

text_resultado = tk.Text(ventana, height=10, width=90)
text_resultado.pack(pady=15)

ventana.mainloop()

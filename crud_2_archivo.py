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
# FUNCIONES CRUD
# =============================

def crear_usuario():
    nombre = entry_nombre.get()
    correo = entry_correo.get()
    contrasena = entry_contrasena.get()
    telefono = entry_telefono.get()
    rol = combo_rol.get()

    if not nombre or not correo or not contrasena or not rol:
        messagebox.showwarning("Error", "Campos obligatorios incompletos")
        return

    id_rol = 1 if rol == "usuario" else 2

    cursor = conexion.cursor()
    sql = """
        INSERT INTO usuario (nombre, correo, contrasena, telefono, id_rol)
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(sql, (nombre, correo, contrasena, telefono, id_rol))
    conexion.commit()

    messagebox.showinfo("Éxito", "Usuario creado correctamente")
    limpiar()

def consultar_usuarios():
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT u.id_usuario, u.nombre, u.correo, r.nombre_rol
        FROM usuario u
        JOIN rol r ON u.id_rol = r.id_rol
    """)

    text.delete("1.0", tk.END)
    for fila in cursor.fetchall():
        text.insert(tk.END, f"{fila}\n")

def actualizar_usuario():
    id_usuario = entry_id.get()
    telefono = entry_telefono.get()

    if not id_usuario:
        messagebox.showwarning("Error", "ID requerido")
        return

    cursor = conexion.cursor()
    sql = "UPDATE usuario SET telefono=%s WHERE id_usuario=%s"
    cursor.execute(sql, (telefono, id_usuario))
    conexion.commit()

    messagebox.showinfo("Éxito", "Usuario actualizado")

def eliminar_usuario():
    id_usuario = entry_id.get()
    if not id_usuario:
        messagebox.showwarning("Error", "ID requerido")
        return

    cursor = conexion.cursor()
    cursor.execute("DELETE FROM usuario WHERE id_usuario=%s", (id_usuario,))
    conexion.commit()

    messagebox.showinfo("Éxito", "Usuario eliminado")

def limpiar():
    entry_id.delete(0, tk.END)
    entry_nombre.delete(0, tk.END)
    entry_correo.delete(0, tk.END)
    entry_contrasena.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)

# =============================
# INTERFAZ
# =============================

ventana = tk.Tk()
ventana.title("CRUD Usuarios - Lava Soft")
ventana.geometry("650x500")

tk.Label(ventana, text="ID Usuario").pack()
entry_id = tk.Entry(ventana)
entry_id.pack()

tk.Label(ventana, text="Nombre").pack()
entry_nombre = tk.Entry(ventana)
entry_nombre.pack()

tk.Label(ventana, text="Correo").pack()
entry_correo = tk.Entry(ventana)
entry_correo.pack()

tk.Label(ventana, text="Contraseña").pack()
entry_contrasena = tk.Entry(ventana, show="*")
entry_contrasena.pack()

tk.Label(ventana, text="Teléfono").pack()
entry_telefono = tk.Entry(ventana)
entry_telefono.pack()

tk.Label(ventana, text="Rol").pack()
combo_rol = tk.StringVar()
tk.OptionMenu(ventana, combo_rol, "usuario", "administrador").pack()

tk.Button(ventana, text="Crear", command=crear_usuario).pack(pady=3)
tk.Button(ventana, text="Consultar", command=consultar_usuarios).pack(pady=3)
tk.Button(ventana, text="Actualizar Teléfono", command=actualizar_usuario).pack(pady=3)
tk.Button(ventana, text="Eliminar", command=eliminar_usuario).pack(pady=3)

text = tk.Text(ventana, height=10, width=70)
text.pack(pady=10)

ventana.mainloop()

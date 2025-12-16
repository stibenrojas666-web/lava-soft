import tkinter as tk
import os

# =============================
# FUNCIONES PARA ABRIR MÓDULOS
# =============================

def abrir_modulo(nombre_archivo):
    os.system(f"python {nombre_archivo}")

# =============================
# VENTANA PRINCIPAL
# =============================

ventana = tk.Tk()
ventana.title("LAVA SOFT - Sistema de Gestión")
ventana.geometry("720x520")
ventana.config(bg="#ECEFF1")

titulo = tk.Label(
    ventana,
    text="LAVA SOFT",
    font=("Arial", 20, "bold"),
    bg="#ECEFF1"
)
titulo.pack(pady=10)

sub = tk.Label(
    ventana,
    text="Sistema de Gestión del Lavadero",
    font=("Arial", 11),
    bg="#ECEFF1"
)
sub.pack(pady=5)

frame = tk.Frame(ventana, bg="#ECEFF1")
frame.pack(pady=20)

# =============================
# BOTONES DE MÓDULOS
# =============================

botones = [
    ("Usuarios", "crud_usuario.py"),
    ("Clientes", "crud_cliente.py"),
    ("Vehículos", "crud_vehiculo.py"),
    ("Servicios", "crud_servicio.py"),
    ("Agenda", "crud_agenda.py"),
    ("Servicio Realizado", "crud_serv_realizado.py"),
    ("Pagos", "crud_pago.py"),
    ("Configuración", "crud_configuracion.py")
]

fila = 0
col = 0

for texto, archivo in botones:
    btn = tk.Button(
        frame,
        text=texto,
        width=22,
        height=2,
        bg="#0A3871",
        fg="white",
        command=lambda a=archivo: abrir_modulo(a)
    )
    btn.grid(row=fila, column=col, padx=10, pady=10)

    col += 1
    if col == 2:
        col = 0
        fila += 1

# =============================
# FOOTER
# =============================
tk.Label(
    ventana,
    text="© Lava Soft – Proyecto académico",
    bg="#ECEFF1",
    font=("Arial", 9)
).pack(side="bottom", pady=10)

ventana.mainloop()

import tkinter as tk
from tkinter import messagebox, ttk

# ===== FUNCIONES LÓGICAS =====

def celsius_a_fahrenheit(celsius):
    """Convierte grados Celsius a Fahrenheit"""
    return (celsius * 9/5) + 32

def generar_tabla(numero):
    """Genera la tabla de multiplicar del número (1 a 10)"""
    tabla = ""
    for i in range(1, 11):
        tabla += f"{numero} x {i} = {numero * i}\n"
    return tabla

# ===== FUNCIONES DE INTERFAZ =====

def abrir_conversion():
    ventana_menu.withdraw()
    ventana_conv = tk.Toplevel()
    ventana_conv.title("🌡️ Conversión de Temperatura")
    ventana_conv.geometry("420x300")
    ventana_conv.config(bg="#eef2ff")

    tk.Label(ventana_conv, text="Conversión de Celsius a Fahrenheit",
             font=("Poppins", 16, "bold"), bg="#eef2ff", fg="#4338ca").pack(pady=20)

    frame = tk.Frame(ventana_conv, bg="#eef2ff")
    frame.pack(pady=10)

    tk.Label(frame, text="Introduce grados Celsius:", bg="#eef2ff",
             font=("Poppins", 12)).grid(row=0, column=0, padx=5, pady=5)

    entrada_celsius = tk.Entry(frame, font=("Poppins", 12), width=10, justify="center")
    entrada_celsius.grid(row=0, column=1, padx=5, pady=5)

    def convertir():
        try:
            c = float(entrada_celsius.get())
            f = celsius_a_fahrenheit(c)
            messagebox.showinfo("Resultado", f"{c:.2f} °C = {f:.2f} °F")
        except ValueError:
            messagebox.showerror("Error", "Por favor, introduce un número válido.")
        finally:
            ventana_conv.destroy()
            ventana_menu.deiconify()

    boton_convertir = tk.Button(ventana_conv, text="Convertir 🔄", command=convertir,
                                bg="#6366f1", fg="white", activebackground="#818cf8",
                                font=("Poppins", 12, "bold"), width=15, relief="flat", bd=0)
    boton_convertir.pack(pady=25)


def abrir_tabla():
    ventana_menu.withdraw()
    ventana_tabla = tk.Toplevel()
    ventana_tabla.title("🧮 Tabla de Multiplicar")
    ventana_tabla.geometry("450x500")
    ventana_tabla.config(bg="#fef2f2")

    tk.Label(ventana_tabla, text="Tabla de multiplicar",
             font=("Poppins", 16, "bold"), bg="#fef2f2", fg="#dc2626").pack(pady=20)

    frame = tk.Frame(ventana_tabla, bg="#fef2f2")
    frame.pack(pady=5)

    tk.Label(frame, text="Introduce un número entero:", bg="#fef2f2",
             font=("Poppins", 12)).grid(row=0, column=0, padx=5, pady=5)

    entrada_num = tk.Entry(frame, font=("Poppins", 12), width=10, justify="center")
    entrada_num.grid(row=0, column=1, padx=5, pady=5)

    texto_tabla = tk.Text(ventana_tabla, height=10, width=25,
                          font=("Consolas", 12), bg="#fff", relief="flat", bd=5)
    texto_tabla.pack(pady=15)

    def mostrar_tabla():
        try:
            num = int(entrada_num.get())
            tabla = generar_tabla(num)
            texto_tabla.delete("1.0", tk.END)
            texto_tabla.insert(tk.END, tabla)
        except ValueError:
            messagebox.showerror("Error", "Introduce un número entero válido.")

    def volver():
        ventana_tabla.destroy()
        ventana_menu.deiconify()

    boton_mostrar = tk.Button(ventana_tabla, text="Mostrar tabla 📊", command=mostrar_tabla,
                              bg="#dc2626", fg="white", activebackground="#f87171",
                              font=("Poppins", 12, "bold"), width=18, relief="flat", bd=0)
    boton_mostrar.pack(pady=5)

    boton_volver = tk.Button(ventana_tabla, text="Volver al menú ↩️", command=volver,
                             bg="#6b7280", fg="white", activebackground="#9ca3af",
                             font=("Poppins", 12, "bold"), width=18, relief="flat", bd=0)
    boton_volver.pack(pady=10)


def salir():
    ventana_menu.destroy()

# ===== INTERFAZ PRINCIPAL =====

ventana_menu = tk.Tk()
ventana_menu.title("🎓 Menú Principal - Proyecto Alberti")
ventana_menu.geometry("450x400")
ventana_menu.config(bg="#f0f9ff")
ventana_menu.resizable(False, False)

# Estilo general
titulo = tk.Label(ventana_menu, text="MENÚ PRINCIPAL",
                  font=("Poppins", 18, "bold"), bg="#f0f9ff", fg="#0ea5e9")
titulo.pack(pady=30)

# Botones decorados
botones = [
    ("1️⃣  Conversión de temperatura", abrir_conversion, "#6366f1", "#818cf8"),
    ("2️⃣  Tabla de multiplicar", abrir_tabla, "#dc2626", "#ef4444"),
    ("🚪  Salir del programa", salir, "#6b7280", "#9ca3af")
]

for texto, comando, color, activo in botones:
    boton = tk.Button(ventana_menu, text=texto, command=comando,
                      bg=color, fg="white", activebackground=activo,
                      font=("Poppins", 12, "bold"), width=30, relief="flat", bd=0)
    boton.pack(pady=10)

pie = tk.Label(ventana_menu,
               text="IES Rafael Alberti - Cádiz 2025",
               font=("Poppins", 10, "italic"),
               bg="#f0f9ff", fg="#64748b")
pie.pack(side="bottom", pady=15)

ventana_menu.mainloop()
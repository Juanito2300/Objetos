import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry  # Importar calendario

# Conexión a la base de datos
def conectar_db():
    return sqlite3.connect("estudiantes.db")

# Funciones CRUD
def insertar():
    if not entry_nombre.get() or not entry_apellido.get() or not entry_celular.get() or not entry_fecha.get():
        messagebox.showwarning("Campos vacíos", "Por favor, completa todos los campos antes de insertar.")
        return

    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO estudiantes (Nombres, Apellidos, NoCelular, FechaNacimiento) VALUES (?, ?, ?, ?)",
                   (entry_nombre.get(), entry_apellido.get(), entry_celular.get(), entry_fecha.get()))
    conn.commit()
    conn.close()
    messagebox.showinfo("Éxito", "Estudiante agregado correctamente")
    actualizar_lista()
    refrescar_campos()

def consultar():
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM estudiantes")
    registros = cursor.fetchall()
    conn.close()

    tabla.delete(*tabla.get_children())
    for row in registros:
        tabla.insert("", "end", values=row)

def modificar():
    if not entry_id.get():
        messagebox.showwarning("Sin ID", "Debes seleccionar un registro para modificar.")
        return

    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE estudiantes SET Nombres=?, Apellidos=?, NoCelular=?, FechaNacimiento=? WHERE id=?",
                   (entry_nombre.get(), entry_apellido.get(), entry_celular.get(), entry_fecha.get(), entry_id.get()))
    conn.commit()
    conn.close()
    messagebox.showinfo("Éxito", "Registro actualizado correctamente")
    actualizar_lista()

def eliminar():
    if not entry_id.get():
        messagebox.showwarning("Sin ID", "Debes seleccionar un registro para eliminar.")
        return

    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM estudiantes WHERE id=?", (entry_id.get(),))
    conn.commit()
    conn.close()
    messagebox.showinfo("Éxito", "Registro eliminado correctamente")
    actualizar_lista()

def actualizar_lista():
    consultar()

# Nueva función para limpiar campos si hay ID y los inputs están llenos
def refrescar_campos():
        entry_id.delete(0, tk.END)
        entry_nombre.delete(0, tk.END)
        entry_apellido.delete(0, tk.END)
        entry_celular.delete(0, tk.END)
        entry_fecha.set_date('2000-01-01')  # Fecha por defecto al limpiar

# Estilizar la interfaz
def aplicar_estilo():
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview", font=("Segoe UI", 10), rowheight=30)
    style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"))
    style.configure("TButton", font=("Segoe UI", 10), padding=6)
    style.configure("TLabel", font=("Segoe UI", 10))
    style.configure("TEntry", padding=5, width=20)

# Crear ventana principal
root = tk.Tk()
root.title("Gestión de Estudiantes")
root.geometry("800x500")
root.configure(bg="#f5f6fa")

aplicar_estilo()

# Contenedor de entradas
frame_form = ttk.Frame(root, padding=10)
frame_form.pack(side=tk.TOP, fill=tk.X)

def crear_fila(label, entry, row):
    ttk.Label(frame_form, text=label).grid(row=row, column=0, sticky="w", padx=5, pady=5)
    entry.grid(row=row, column=1, sticky="w", padx=5, pady=5)

# Campo ID oculto
entry_id = ttk.Entry(frame_form)
entry_id.grid_forget()

# Campos visibles
entry_nombre = ttk.Entry(frame_form, width=30)
crear_fila("Nombre:", entry_nombre, 0)

entry_apellido = ttk.Entry(frame_form, width=30)
crear_fila("Apellido:", entry_apellido, 1)

entry_celular = ttk.Entry(frame_form, width=30)
crear_fila("No. Celular:", entry_celular, 2)

entry_fecha = DateEntry(frame_form , width=30, date_pattern='yyyy-mm-dd', locale='es_ES')
crear_fila("Fecha de Nacimiento:", entry_fecha, 3)

# Botones de acción
frame_botones = ttk.Frame(root, padding=10)
frame_botones.pack(side=tk.TOP, fill=tk.X)

ttk.Button(frame_botones, text="Insertar", command=insertar).pack(side=tk.LEFT, padx=5)
ttk.Button(frame_botones, text="Consultar", command=consultar).pack(side=tk.LEFT, padx=5)
ttk.Button(frame_botones, text="Modificar", command=modificar).pack(side=tk.LEFT, padx=5)
ttk.Button(frame_botones, text="Eliminar", command=eliminar).pack(side=tk.LEFT, padx=5)
ttk.Button(frame_botones, text="Refrescar", command=refrescar_campos).pack(side=tk.LEFT, padx=5)  # Nuevo botón

# Tabla con Scrollbars
frame_tabla = ttk.Frame(root, padding=10)
frame_tabla.pack(fill=tk.BOTH, expand=True)

columnas = ("ID", "Nombre", "Apellido", "No. Celular", "Fecha de Nacimiento")
tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")

for col in columnas:
    tabla.heading(col, text=col)
    tabla.column(col, anchor=tk.CENTER, width=150)

# Scroll vertical
scroll_y = ttk.Scrollbar(frame_tabla, orient=tk.VERTICAL, command=tabla.yview)
tabla.configure(yscrollcommand=scroll_y.set)
scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

# Scroll horizontal
scroll_x = ttk.Scrollbar(frame_tabla, orient=tk.HORIZONTAL, command=tabla.xview)
tabla.configure(xscrollcommand=scroll_x.set)
scroll_x.pack(side=tk.BOTTOM, fill=tk.X)

tabla.pack(fill=tk.BOTH, expand=True)

# Cargar registro seleccionado en campos
def seleccionar_fila(event):
    seleccion = tabla.focus()
    if seleccion:
        valores = tabla.item(seleccion, "values")
        if valores:
            entry_id.delete(0, tk.END)
            entry_id.insert(0, valores[0])
            entry_nombre.delete(0, tk.END)
            entry_nombre.insert(0, valores[1])
            entry_apellido.delete(0, tk.END)
            entry_apellido.insert(0, valores[2])
            entry_celular.delete(0, tk.END)
            entry_celular.insert(0, valores[3])
            entry_fecha.set_date(valores[4])

tabla.bind("<<TreeviewSelect>>", seleccionar_fila)

# Cargar datos al iniciar
actualizar_lista()
root.mainloop()
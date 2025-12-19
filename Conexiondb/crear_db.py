import sqlite3

# Conexión o creación de la base de datos
conn = sqlite3.connect('estudiantes.db')
cursor = conn.cursor()

# Crear la tabla
cursor.execute('''
CREATE TABLE IF NOT EXISTS Estudiantes (
    Id INTEGER PRIMARY KEY AUTOINCREMENT,
    Nombres TEXT NOT NULL,
    Apellidos TEXT NOT NULL,
    NoCelular TEXT NOT NULL,
    FechaNacimiento TEXT NOT NULL
)
''')

conn.commit()
conn.close()

print("Base de datos y tabla 'Estudiantes' creadas correctamente.")
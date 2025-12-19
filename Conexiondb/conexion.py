import sqlite3

def conectar():
    try:
        conn = sqlite3.connect('estudiantes.db')
        return conn
    except sqlite3.Error as e:
        print("Error al conectar con la base de datos:", e)
        return None
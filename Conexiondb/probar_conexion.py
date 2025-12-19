from conexion import conectar

conn = conectar()
if conn:
    print("Conexión exitosa a la base de datos.")
    conn.close()
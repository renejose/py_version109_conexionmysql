import mysql.connector
# Configurar la conexión
conexion = mysql.connector.connect(
    host="localhost",       # o la IP del servidor
    user="root",
    password="",
    database="bancario_2"
)


# Crear un cursor para ejecutar consultas
cursor = conexion.cursor()

# Ejecutar una consulta
cursor.execute("SELECT * FROM clientes")

# Obtener los resultados
for fila in cursor.fetchall():
    print(fila)

# Cerrar cursor y conexión
cursor.close()
conexion.close()
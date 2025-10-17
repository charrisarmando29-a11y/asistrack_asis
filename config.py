import psycopg2

def conectar():
    try:
        conexion = psycopg2.connect(
            user="postgres",
            password="123456",  # 👈 tu contraseña real
            host="localhost",
            port="5432",
            database="colegio"
        )
        # 👇 Esto arregla el error de decodificación (acentos y eñes)
        conexion.set_client_encoding('LATIN1')

        print("✅ Conexión a PostgreSQL establecida correctamente.")
        return conexion

    except (Exception, psycopg2.Error) as error:
        print("❌ Error al conectar a PostgreSQL:", error)
        return None


def desconectar(conexion):
    if conexion is not None:
        conexion.close()
        print("🔌 Conexión a PostgreSQL cerrada.")


# 🔥 Función centralizada para usar en todo tu app
def get_db_connection():
    return conectar()

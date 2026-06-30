import sqlite3

DATABASE_NAME = "agroclima.db"

def get_db_connection():
    """Establece una conexión con la base de datos SQLite."""
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row  # Permite acceder a las columnas por su nombre como un diccionario
    return conn

def init_db():
    """Crea las tablas necesarias en la base de datos si no existen."""
    conn = get_db_connection()
    cursor = conn.cursor()

    # 1. Tabla de Usuarios (para el Login y Autenticación)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # 2. Tabla de Historial (para guardar ubicaciones, climas y diagnósticos de IA)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS historial_diagnosticos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER,
            localidad TEXT NOT NULL,
            temperatura REAL,
            clima_estado TEXT,
            resultado_ia TEXT,
            fecha_consulta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
        )
    ''')

    # 3. Tabla de Partidas (para persistir el estado del minijuego)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS partidas_granja (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER UNIQUE,
            monedas INTEGER DEFAULT 100,
            puntos INTEGER DEFAULT 0,
            temporada INTEGER DEFAULT 1,
            FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
        )
    ''')

    conn.commit()
    conn.close()
    print("¡Base de datos e infraestructura de tablas inicializadas con éxito!")

if __name__ == "__main__":
    init_db()
import sqlite3


def conectar():
    return sqlite3.connect("clinic.db")


def crear_tablas():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pacientes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cedula TEXT,
        nombre TEXT,
        telefono TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS medicos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        especialidad TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS turnos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        paciente TEXT NOT NULL,
        medico TEXT NOT NULL,
        fecha TEXT NOT NULL,
        hora TEXT NOT NULL
    )
    
    """)

    conn.commit()
    conn.close()

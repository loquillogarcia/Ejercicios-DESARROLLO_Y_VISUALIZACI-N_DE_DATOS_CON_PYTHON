import sqlite3
import os

def conectar_bbdd(ruta_db):
    if not os.path.exists(ruta_db):
        return None
    try:
        con = sqlite3.connect(ruta_db)
        con.execute("PRAGMA foreign_keys = ON;")
    except Exception as e:
        print(e)
        return None
    return con
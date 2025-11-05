import sqlite3
import os
import pandas as pd

# con = sqlite3.connect('C:/sqlite/academia.db')
# cur = con.cursor()
# con.commit()
# con.close()
# print(ret)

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

ruta_db = 'C:/sqlite/academia.db'
con = conectar_bbdd(ruta_db)
if conectar_bbdd == None:
    print(f"Error en la conexión con la base de datos en {ruta_db}")
    print(f"Conexión con la base de datos")
con.close()


# Consultas con pandas

# ruta_db = 'c:/sqlite/academia.db'
# con = conectar_bbdd(ruta_db)
# if con == None:
#     print(f"Error de conexión con BBDD en {ruta_db}")
# else:
#     df1 = pd.read_sql("SELECT id, nombre FROM comunidades", con)
#     df1.to_excel('c:/sqlite/export/comunidades.xlsx')
#     con.close()
#     print(df1)


# Consultas con pandas

ruta_db = 'c:/sqlite/academia.db'
con = conectar_bbdd(ruta_db)
if con == None:
    print(f"Error de conexión con BBDD en {ruta_db}")
else:
    df1 = pd.read_sql("SELECT c.nombre AS 'Nombre Comunidad', p.nombre AS 'Nombre Provincia' FROM comunidades c JOIN provincias p ON p.comunidad_id = c.id ORDER BY c.nombre, p.nombre;", con)
    li = sorted(df1[['Nombre Comunidad','Nombre Provincia']].values.tolist())
    print(li)
    con.close()
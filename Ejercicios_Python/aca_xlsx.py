import sqlite3
import os
import pandas as pd
import s3

# con = sqlite3.connect('C:/sqlite/academia.db')
# cur = con.cursor()
# con.commit()
# con.close()
# print(ret)

# ruta_db = 'C:/sqlite/academia.db'
# con = s3.conectar_bbdd(ruta_db)
# if s3.conectar_bbdd == None:
#     print(f"Error en la conexión con la base de datos en {ruta_db}")
#     print(f"Conexión con la base de datos")
# con.close()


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

# ruta_db = 'c:/sqlite/academia.db'
# con = s3.conectar_bbdd(ruta_db)
# if con == None:
#     print(f"Error de conexión con BBDD en {ruta_db}")
# else:
#     df1 = pd.read_sql("SELECT id, nombre FROM comunidades", con)
#     l1 = sorted(df1['nombre'])
#     with pd.ExcelWriter("c:/evpython/exports/Comunidades_Provincias.xlsx") as writer:
#         for x in l1:
#             dfAux = pd.read_sql(f"SELECT nombre FROM provincias WHERE comunidad_id = (SELECT id FROM comunidades WHERE nombre = '{x}') ORDER BY nombre", con)
#             dfAux.to_excel(writer, sheet_name=f"{x}", index=False, header=False)

#     con.close()
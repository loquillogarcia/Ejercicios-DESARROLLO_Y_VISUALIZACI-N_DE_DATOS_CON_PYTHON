import s3
import pandas as pd


ruta_db = 'c:/sqlite/academia.db'
con = s3.conectar_bbdd(ruta_db)
if con == None:
    print(f"Error de conexión con BBDD en {ruta_db}")
else:
  
    sql = """
    SELECT com.nombre AS comunidad, pro.nombre AS provincia
    FROM provincias pro
    JOIN comunidades com ON com.id = pro.comunidad_id
    ORDER BY com.nombre, pro.nombre
    """
    df = pd.read_sql(sql, con)
    con.close()

    for comunidad, grupo in df.groupby('comunidad'):
        print(f"{comunidad}")
        print('-' * len(comunidad))
        print(grupo['provincia'].to_string(index=False, header=False))

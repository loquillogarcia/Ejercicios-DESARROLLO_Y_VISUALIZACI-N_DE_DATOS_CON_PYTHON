import s3
import pandas as pd
import datetime as dt


ruta_db = 'C:/sqlite/databases/academia.db'
con = s3.conectar_bbdd(ruta_db)
if con == None:
    print(f"Error de conexión con BBDD en {ruta_db}")
    quit()

qry = """
SELECT com.nombre comunidad, pro.nombre provincia
FROM provincias pro
JOIN comunidades com ON com.id = pro.comunidad_id
ORDER BY comunidad, provincia
"""

dfAll = pd.read_sql(qry, con)

# dNow = dt.datetime.now()
# for x in range(5000):
#     sGrp = ''
#     for key, row in dfAll.iterrows():
#         if sGrp != row['comunidad']:
#             sGrp = row['comunidad']
#         #     print(f"\n{row['comunidad']}\n{'-'*len(row['comunidad'])}")
#         # print(row['provincia'])
# print(f"Iterrows: {dt.datetime.now()-dNow}")


# dNow = dt.datetime.now()
# for x in range(5000):
#     l1 = sorted(set(dfAll['comunidad']))
#     for x in l1:
#         # print(f"{x}\n{'-'*len(x)}")
#         for y in dfAll[dfAll['comunidad']==x]['provincia']:
#             pass
#             # print(y)
# print(f"  Filter: {dt.datetime.now()-dNow}")


# dNow = dt.datetime.now()
# for x in range(5000):
#     l1 = dfAll['comunidad'].drop_duplicates().values
#     l2 = list(dfAll.groupby(['comunidad'])['provincia'].transform(lambda x: '\n'.join(x)).drop_duplicates())
#     lCom = list(zip(l1,l2))
#     for x in lCom:
#         pass
#         # print(f"{x[0]}\n{'-'*len(x[0])}\n{x[1]}\n")
# print(f"     Zip: {dt.datetime.now()-dNow}")


# dNow = dt.datetime.now()
# for x in range(5000):
dfAll['grp'] = dfAll['comunidad']
dfGrp = dfAll.groupby(by='grp')[['comunidad','provincia']].apply(lambda x: '\n' + x.comunidad + ':\n' + ('\n'.join(x.provincia))).drop_duplicates()
for x in dfGrp:
    # pass
    print(x)
# print(f" GroupBy: {dt.datetime.now()-dNow}")


import os, s3
import pandas as pd
import datetime as dt
from configparser import ConfigParser

def letradni(dni):
    ret = None
    if  dni.isdigit():
        ret = 'TRWAGMYFPDXBNJZSQVHLCKE'[int(dni)%23]
    return ret

parser = ConfigParser()
parser.read('config.ini')
sDirectorio = parser.get('CARGAS','sDirectorio')
sCabecera = parser.get('CARGAS','sCabecera')
sFormato = parser.get('CARGAS','sFormato')
sExtension = parser.get('CARGAS','sExtension')
sOrden = parser.get('CARGAS','sOrden')
iDiasRetraso = parser.get('CARGAS','iDiasRetraso')
lOrden = sOrden.split(',')

dFecha = dt.datetime.now()
if iDiasRetraso.isdigit() and int(iDiasRetraso) > 0:
    dFecha -= dt.timedelta(days=int(iDiasRetraso))

sRuta = 'C:/sqlite/academia.db'
conn = s3.conectar_bbdd(sRuta)
if conn == None:
    print(f"Error de conexión con BBDD en {sRuta}")
    quit()
cursor = conn.cursor()

sLog = f"Procesando día {dFecha.strftime(sFormato)}\n"
for tabla in lOrden:
    sFile = f"{sDirectorio}{sCabecera}{tabla}{dFecha.strftime(sFormato)}.{sExtension}"
    if os.path.exists(sFile):
        lAcciones = []
        df = pd.read_csv(sFile)
        lCampos = list(df.columns)
        if 'telefono' in lCampos:
            print(f"{tabla} depurar teléfono")
        for idx, row in df.iterrows():
            sCmd = ''
            sCmd2 = ''
            if tabla == lOrden[0]: # alumnos
                dni = '0'*(9-len(row.dni)) + row.dni
                if dni[-1] != letradni(dni[:-1]):
                    lAcciones.append('00. Descartado DNI KO')
                else:
                    lValues = [(x.replace(',','½') if isinstance(x,str) else x) for x in row]
                    lValues[lCampos.index('dni')] = dni
                    cursor.execute(f"SELECT id FROM alumnos WHERE dni = '{dni}'")
                    alumno = cursor.fetchone()
                    if alumno == None:
                        if pd.isna(row.nombre) or pd.isna(row.apellidos) or pd.isna(row.direccion) or pd.isna(row.telefono) or pd.isna(row.email):
                            lAcciones.append('01. Descartado Campos KO')
                        else:
                            lAcciones.append('1.Insertado')
                            sCmd = f"INSERT INTO {tabla} ({', '.join(lCampos)}) VALUES ({(str(lValues)[1:-1]).replace('½',',')})"
                    else:
                        if pd.isna(row.nombre) and pd.isna(row.apellidos) and pd.isna(row.direccion) and pd.isna(row.telefono) and pd.isna(row.email):
                            sCmd = f"DELETE FROM {tabla} WHERE id = {alumno[0]}"
                            sCmd2 = f"DELETE FROM asistencias WHERE alumno_id = {alumno[0]}"
                            lAcciones.append('3.Borrado')
                        else:
                            sCmd = f"UPDATE {tabla} SET"
                            cont = 0
                            for ind in range(len(lCampos)):
                                if lCampos[ind] != 'dni' and not pd.isna(lValues[ind]):
                                    sCmd += f"{',' if cont > 0 else ''} {lCampos[ind]} ={[(x.replace('½',',') if isinstance(x,str) else x) for x in str(lValues)[1:-1].split(',')][ind]}"
                                    cont += 1
                            sCmd += f" WHERE id = {alumno[0]}"
                            lAcciones.append('2.Actualizado')
                if len(sCmd) > 0:
                    if len(sCmd2) > 0:
                        print(sCmd2)
                        cursor.execute(sCmd2)
                    print(sCmd)
                    cursor.execute(sCmd)
                    sCmd = ''
                    sCmd2 = ''
            else: # asistencias
                dni = '0'*(9-len(row.dni)) + row.dni
                if dni[-1] != letradni(dni[:-1]):
                    lAcciones.append('00.Descartado DNI KO')
                else:
                    sQry = f"""
SELECT alumno_id, curso_id FROM (
(SELECT id alumno_id FROM alumnos WHERE dni = '{row.dni}'),
(SELECT id curso_id FROM cursos WHERE codigointerno = '{row.codigointerno}'))"""
                    cursor.execute(sQry)
                    check = cursor.fetchone()
                    if check == None:
                        lAcciones.append('01.Descartado DNI/codint')
                    else:
                        if not dFecha - dt.datetime.strptime(row.fecha,'%Y-%m-%d') >= dt.timedelta(days=1):
                            lAcciones.append('02.Descartado Fecha')
                        else:
                            lAcciones.append('1.Insertado')
                            sCmd = f"INSERT INTO asistencias (alumno_id, curso_id, fecha) VALUES ({check[0]},{check[1]},'{row.fecha}')"
                            print(sCmd)
                if len(sCmd) > 0:
                    cursor.execute(sCmd)
                    sCmd = ''
    df['acciones'] = lAcciones
    if tabla == lOrden[0]: # alumnos
        sLog += df[['acciones','dni','nombre','apellidos','direccion','telefono','email']].sort_values('acciones').to_string(index=False)
    else: # asistencias
        sLog += df[['acciones','dni','codigointerno','fecha']].sort_values('acciones').to_string(index=False)

conn.commit()
conn.close()

f = open(f"{sDirectorio}carga_{dFecha.strftime(sFormato)}.log",'wt')
f.write(sLog)
f.close()
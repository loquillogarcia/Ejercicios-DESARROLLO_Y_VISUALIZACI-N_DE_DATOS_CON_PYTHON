import os
import sqlite3 as s3
import pandas as pd
import zipfile
from datetime import datetime as dt
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
from openpyxl.styles import Font, PatternFill, Border, Side


def conectar_bbdd(ruta_db):
    if not os.path.exists(ruta_db):
        return None
    try:
        con = s3.connect(ruta_db)
        con.execute("PRAGMA foreign_keys = ON;")
    except Exception as e:
        print(e)
        return None
    return con


# FUNCIONES DE UTILIDAD
def log_message(message: str):
    """Escribe mensajes en el log diario"""
    log_dir = "c:/evpython/logs"
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(log_dir, f"exportreport_{dt.now():%Y%m%d}.log")
    timestamp = dt.now().strftime("%Y%m%d %H:%M")
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")
    print(f"[{timestamp}] {message}")


# FUNCIÓN PRINCIPAL
def export_reports():
    sRuta = 'C:/sqlite/academia.db'
    conn = conectar_bbdd(sRuta)
    if conn == None:
        print(f"Error de conexión con BBDD en {sRuta}")
        return
    cursor = conn.cursor()

    #Leer configuración de informes
    cursor.execute("""
        SELECT dbpath, filepath, filename, filedateformat, fileextension, executeorder, sqlquery
        FROM exportreport
        ORDER BY executeorder;
    """)
    reports = cursor.fetchall()

    if not reports:
        log_message("No hay registros en exportreport.")
        conn.close()
        return

    #Procesar cada informe
    for dbpath, filepath, filename, filedateformat, fileextension, executeorder, sqlquery in reports:
        try:
            log_message(f"Procesando informe #{executeorder}: {filename}{fileextension}")

            if not os.path.exists(dbpath):
                log_message(f"ERROR: No existe la base de datos origen: {dbpath}")
                continue

            os.makedirs(filepath, exist_ok=True)

            now = dt.now()
            full_filename = f"{filename}{now.strftime(filedateformat)}.{fileextension}"
            full_path = os.path.join(filepath, full_filename)

            if os.path.exists(full_path):
                log_message(f"Archivo ya existe, se omite: {full_path}")
                continue

            # Ejecutar consulta
            db_conn = s3.connect(dbpath)
            df = pd.read_sql_query(sqlquery, db_conn)
            db_conn.close()

            # Exportar según formato
            if fileextension == "csv":
                df.to_csv(full_path, index=False, encoding="utf-8-sig")
            elif fileextension == "xlsx":
                df.to_excel(full_path, index=False)
                aplicar_formato_excel(full_path, df)
            elif fileextension == "zip":
                tmp_csv = full_path.replace(".zip", ".csv")
                df.to_csv(tmp_csv, index=False, encoding="utf-8-sig")
                with zipfile.ZipFile(full_path, "w", zipfile.ZIP_DEFLATED) as zf:
                    zf.write(tmp_csv, os.path.basename(tmp_csv))
                os.remove(tmp_csv)
            else:
                log_message(f"ERROR: Extensión no soportada {fileextension}")
                continue

            log_message(f"Informe exportado correctamente: {full_path}")

        except Exception as e:
            log_message(f"ERROR exportando informe {filename}: {e}")

    conn.close()
    log_message("Proceso finalizado correctamente.")


def aplicar_formato_excel(sFile, dfQry):
    """Aplica formato visual a un archivo Excel exportado"""
    try:
        # Crear copia del dataframe para calcular longitudes
        dfCal = dfQry.copy().astype(str)
        lWidths = [dfCal[x].str.len().max() for x in dfQry.columns]
        lWidths = [int(x) * 1.35 for x in lWidths]  # factor de corrección

        # Definir estilos
        fontHead = Font(color="FFFF00", bold=True)
        fillHead = PatternFill(start_color="1D1DDA", end_color="1D1DDA", fill_type='solid')
        bordHead = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thick')
        )

        wb = load_workbook(sFile)
        ws = wb.active
        cont = 1

        # Aplicar formato a cabecera
        for cell in ws[1]:
            cell.font = fontHead
            cell.fill = fillHead
            cell.border = bordHead
            ws.column_dimensions[get_column_letter(cont)].width = lWidths[cont - 1]
            cont += 1

        wb.save(sFile)
        log_message(f"Formato Excel aplicado correctamente: {sFile}")

    except Exception as e:
        log_message(f"ERROR aplicando formato Excel: {e}")


# EJECUCIÓN PRINCIPAL
if __name__ == "__main__":
    export_reports()
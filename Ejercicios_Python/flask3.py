import s3
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def formedificios():
    conn = s3.conectar_bbdd('c:/sqlite/academia.db')
    cursor = conn.cursor()
    ret = cursor.execute('SELECT id, nombre FROM provincias')
    sProv = '<select id="provincia" name="provincia">'
    for x in ret:
        sProv += f'<option value="{x[0]}">{x[1]}</option>'
    sProv += '</select>'
    conn.close()
    pag = f'''<!doctype html>
<html>
<head>
<title>Formulario Insertar Edificios</title>
</head>
<body>
<h1>Introduce tus datos</h1>
<form action="/insertaredi" method="post">
    <input type="text" id="nombre" name="nombre" required placeholder="Nombre del edificio ...">
    <br><br>
    <input type="text" id="direccion" name="direccion" required placeholder="Dirección">
    <br><br>
    <input type="text" id="telefono" name="telefono" required placeholder="Telefono">
    <br><br>
    <input type="text" id="numaulas" name="numaulas" required placeholder="Número de aulas">
    <br><br>
    {sProv}
    <br><br>
    <button type="submit">Enviar</button>
</form>
</body>
</html>'''
    return pag

@app.route('/insertaredi', methods=['POST'])
def insertaredi():
    nombre = request.form['nombre']
    direccion = request.form['direccion']
    telefono = request.form['telefono']
    numaulas = request.form['numaulas']
    provincia = request.form['provincia']
    try:
        conn = s3.connlite('c:/sqlite/academia.db')
        cursor = conn.cursor()
        cursor.execute(f"""INSERT INTO edificios (nombre, direccion, telefono, numero_aulas, provincia_id) 
                           VALUES ('{nombre}','{direccion}','{telefono}',{numaulas},{provincia})""")
        conn.commit()
        conn.close()
        mensaje = f"El edificio {nombre} ha sido dado de alta."
    except ValueError:
        mensaje = f"Ocurrió un error en la inserción del edificio."
    return render_template('resultedificios.html', mensaje=mensaje)


if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def formulario():
    return render_template('formulario.html')

@app.route('/procesar', methods=['POST'])
def procesar():
    nombre = request.form['nombre']
    edad = request.form['edad']
    subvencion = request.form['subvencion']
    fecha = request.form['fecha']
    try:
        edad = int(edad)
        mensaje = f"Hola {nombre}, el año que viene tendrás {edad + 1} años, la fecha es {fecha} y tienes subvención {subvencion}."
    except ValueError:
        mensaje = f"Por favor, escribe una edad válida."
    return render_template('resultado.html', mensaje=mensaje)

@app.route('/pagina/<int:pagina>/')
def paginar(pagina):
    return f'<h1>Estás en la página {pagina}</h1>'

@app.route('/htmlbasico/')
def htmlbasico():
    return render_template('htmlbasico.html')

@app.route('/pruebas/')
def pruebas():
    return render_template('pruebas.html')

@app.route('/lominimo/')
def lominimo():
    return '''
<html>
<head>
    <meta charset="UTF-8">
    <title>Librería</title>
</head>
<body>
<h2>Lo mínimo que se despacha</h2>
</body>
</html>'''

if __name__ == '__main__':
    app.run(debug=True)


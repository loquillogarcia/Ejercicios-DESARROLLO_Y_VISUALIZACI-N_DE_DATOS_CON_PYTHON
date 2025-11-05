from flask import Flask

app = Flask(__name__)

quijote = {1:'Que trata de la condición y ejercicio del famoso y valiente hidalgo don Quijote de la Mancha',
           2:'Que trata de la primera salida que de su tierra hizo el ingenioso don Quijote',
           3:'Donde se cuenta la graciosa manera que tuvo don Quijote en armarse caballero',
           4:'De lo que le sucedió a nuestro caballero cuando salió de la venta',
           5:'Donde se prosigue la narración de la desgracia de nuestro caballero',}
lazarillo = {1:'Tratado primero',
             2:'Tratado segundo',
             3:'Tratado tercero',
             4:'Tratado cuarto',}
buenamor = {1:'Aquí diso de cómo el arçipreste rogó a Dios, que le diese graçia que podiese faser este libro',
            2:'Gosos de Santa María',
            3:'Aquí fabla de cómo todo ome entre los sus cuydados se deve alegrar: et de la disputación que los griegos et los romanos en uno ovieron',
            4:'Aquí dise de cómo segund natura los omes e las otras animalias quieren aver compañía con las fembras',
            5:'De cómo el arcipreste fuer enamorado',}
dicTitulos = {'quijote':quijote, 'lazarillo':lazarillo, 'buenamor':buenamor}

# http://127.0.0.1:5000/buenamor/capitulo/4

@app.route('/')
def inicio():
    cad = '<p>Bienvenido a la librería</p>'
    for x in dicTitulos:
        cad += f"<p><b>{x}</b></p>"
    cad += '<p>Instrucciones: http://127.0.0.1:5000/(libro)/capitulo/(capitulo)</p>'
    return cad

@app.route('/<libro>/capitulo/<int:capitulo>/')
def capitulo(libro, capitulo):
    if libro in dicTitulos:
        if capitulo <= 0:
            cad = "<p>El capítulo debe ser mayor que 0</p>"
        else:
            dLib = dicTitulos[libro]
            if capitulo > len(dLib):
                cad = f"<p>El libro {libro} sólo tiene {len(dLib)} capítulos</p>"
            else:
                cad = f"<p>Capítulo {capitulo} del libro {libro}</p><p><b>{dLib[capitulo]}</b></p>"
    else:
        cad = f"Lo siento, no tenemos el libro {libro}"
    return f"<h1>Estás en la librería:</h1>{cad}"

if __name__ == '__main__':
    app.run(debug=True)
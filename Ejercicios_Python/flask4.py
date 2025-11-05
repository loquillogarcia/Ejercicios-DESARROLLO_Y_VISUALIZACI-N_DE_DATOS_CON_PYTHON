from flask import Flask, render_template, request
import s3

app = Flask(__name__)

def get_profesores(offset=0, limit=20):
    conn = s3.conectar_bbdd('c:/sqlite/academia.db')
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, nombre, apellidos, direccion, dni, telefono, email, preciohora
        FROM profesores
        LIMIT ? OFFSET ?
    """, (limit, offset))
    profesores = cursor.fetchall()
    conn.close()
    return profesores

def get_total_profesores():
    conn = s3.conectar_bbdd('c:/sqlite/academia.db')
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM profesores")
    total = cursor.fetchone()[0]
    conn.close()
    return total

@app.route('/', methods=['GET', 'POST'])
def listar_profesores():
    # Defaults
    registros_por_pagina = int(request.args.get('registros', 20))
    pagina = int(request.args.get('pagina', 1))

    # Calcular offset
    offset = (pagina - 1) * registros_por_pagina

    # Obtener profesores
    profesores = get_profesores(offset=offset, limit=registros_por_pagina)
    total = get_total_profesores()
    total_paginas = (total + registros_por_pagina - 1) // registros_por_pagina

    return render_template('profesores.html', profesores=profesores, pagina=pagina, registros_por_pagina=registros_por_pagina, total_paginas=total_paginas
    )

if __name__ == '__main__':
    app.run(debug=True)
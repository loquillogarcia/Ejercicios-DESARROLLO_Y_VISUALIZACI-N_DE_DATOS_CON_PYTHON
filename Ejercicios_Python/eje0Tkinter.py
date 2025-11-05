import tkinter as tk
from tkinter import ttk, messagebox
import s3

DB_PATH = 'c:/sqlite/academia.db'

def conectar_db():
    c = s3.conectar_bbdd(DB_PATH)
    if c == None:
        messagebox.showerror("Error", "Error conectando a la BBDD")
        quit()
    return c

def cargar_cursos():
    for fila in tree.get_children():
        tree.delete(fila)
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, denominacion, codigointerno FROM cursos")
    for curso in cursor.fetchall():
        tree.insert("", tk.END, values=curso)
    conn.close()

def cargar_profesores():
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("SELECT pro.id, pro.nombre||' '||pro.apellidos||' ('||pro.dni||')' nombre FROM profesores pro")
    profesores = cursor.fetchall()
    conn.close()
    return profesores

def cargar_aulas():
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("""SELECT aul.id, aul.denominacion||' - '||edi.nombre||' ('||prv.nombre||')' nombre
                      FROM aulas aul
                      JOIN edificios edi ON edi.id = aul.edificio_id 
                      JOIN provincias prv ON prv.id = edi.provincia_id""")
    aulas = cursor.fetchall()
    conn.close()
    return aulas

def seleccionar_curso(event):
    seleccionado = tree.focus()
    if seleccionado:
        valores = tree.item(seleccionado, "values")
        curso_id = valores[0]
        conn = conectar_db()
        cursor = conn.cursor()
        cursor.execute(f"""SELECT cur.id, cur.denominacion, cur.codigointerno, cur.codigoexterno, cur.subvencionado, 
                                  cur.horas, pro.nombre||' '||pro.apellidos||' ('||pro.dni||')', 
                                  aul.denominacion||' - '||edi.nombre||' ('||prv.nombre||')'
                           FROM cursos cur 
                           JOIN profesores pro ON pro.id = cur.profesor_id 
                           JOIN aulas aul ON aul.id = cur.aula_id 
                           JOIN edificios edi ON edi.id = aul.edificio_id
                           JOIN provincias prv ON prv.id = edi.provincia_id WHERE cur.id = {curso_id}""")
        curso = cursor.fetchone()
        conn.close()

        entrada_id.config(state="normal")
        entrada_id.delete(0, tk.END)
        entrada_id.insert(0, curso[0])
        entrada_id.config(state="disabled")
        entrada_denominacion.delete(0, tk.END)
        entrada_denominacion.insert(0, curso[1])
        entrada_codigointerno.delete(0, tk.END)
        entrada_codigointerno.insert(0, curso[2])
        entrada_codigoexterno.delete(0, tk.END)
        entrada_codigoexterno.insert(0, curso[3])
        combo_subvencionado.set(curso[4])
        entrada_horas.delete(0, tk.END)
        entrada_horas.insert(0,curso[5])
        combo_profesores.set(curso[6])
        combo_aulas.set(curso[7])
        boton_guardar.config(state="normal")
        boton_borrar.config(state="normal")
        boton_crear.config(state="disabled")

def guardar_cambios():
    if messagebox.askquestion("Question!", "Estás seguro que quieres guardar?", type="yesno") == 'no':
        return
    curso_id = entrada_id.get()
    denominacion = entrada_denominacion.get().replace("'","''")
    codigointerno = entrada_codigointerno.get().replace("'","''")
    codigoexterno = entrada_codigoexterno.get().replace("'","''")
    subvencionado = combo_subvencionado.get()
    horas = entrada_horas.get()
    if not horas.isnumeric() or int(horas) < 90 or int(horas) > 900:
        messagebox.showerror("Error", "Horas debe estar entre 90 y 900.")
        return
    profesor = combo_profesores.get()
    profesor_id = [key for key, val in datos_profesores if val == profesor][0]
    aula = combo_aulas.get()
    aula_id = [key for key, val in datos_aulas if val == aula][0]
    if not horas.isnumeric():
        messagebox.showerror("Error", "Error de formato en el campo horas.")
        return

    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute(f"""UPDATE cursos SET denominacion='{denominacion}', codigointerno='{codigointerno}', codigoexterno='{codigoexterno}', subvencionado='{subvencionado}',
                       horas={horas}, profesor_id = {profesor_id}, aula_id = {aula_id} WHERE id={curso_id}""")
    conn.commit()
    conn.close()
    cargar_cursos()
    limpiar_formulario()
    messagebox.showinfo("Éxito", "Curso guardado correctamente.")

def borrar_registro():
    tiene_asistencia = cursor.fetchone()[0] > 0
    if tiene_asistencia:
        messagebox.showerror("Error", "No se puede borrar el curso, ya que tiene registros de asistencia.")
        return
    if messagebox.askquestion("Question!", "Estás seguro que quieres borrar el registro?", type="yesno") == 'no':
        return
    curso_id = entrada_id.get()
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute(f"DELETE FROM cursos WHERE id = {curso_id}")
    conn.commit()
    conn.close()
    cargar_cursos()
    limpiar_formulario()
    messagebox.showinfo("Éxito", "Curso guardado correctamente.")

def limpiar_formulario():
    entrada_id.config(state="normal")
    entrada_id.delete(0, tk.END)
    entrada_id.config(state="disabled")
    entrada_denominacion.delete(0, tk.END)
    entrada_codigointerno.delete(0, tk.END)
    entrada_codigoexterno.delete(0, tk.END)
    combo_subvencionado.set('')
    entrada_horas.delete(0, tk.END)
    combo_profesores.set('')
    combo_aulas.set('')
    boton_guardar.config(state="disabled")
    boton_borrar.config(state="disabled")
    boton_crear.config(state="normal")

def crear_nuevo():
    denominacion = entrada_denominacion.get().replace("'","''")
    codigointerno = entrada_codigointerno.get().replace("'","''")
    codigoexterno = entrada_codigoexterno.get().replace("'","''")
    subvencionado = combo_subvencionado.get()
    horas = entrada_horas.get()
    profesor = combo_profesores.get()
    aula = combo_aulas.get()
    if denominacion == '' or codigointerno == '' or codigoexterno == '' or subvencionado == '' or horas == '' or not horas.isnumeric() or profesor == '' or aula == '':
        messagebox.showerror("Error", "Todos los campos son obligatorios y horas debe ser numérico.")
        return
    profesor_id = [key for key, val in datos_profesores if val == profesor][0]
    aula_id = [key for key, val in datos_aulas if val == aula][0]    
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute(f"INSERT INTO cursos (denominacion,codigointerno,codigoexterno,subvencionado,horas,profesor_id,aula_id) VALUES ('{denominacion}','{codigointerno}','{codigoexterno}','{subvencionado}',{horas},{profesor_id},{aula_id})")
    conn.commit()
    conn.close()
    limpiar_formulario()
    cargar_cursos()
    messagebox.showinfo("Éxito", "Curso creado correctamente.")

# Ventana principal
ventana = tk.Tk()
# CRUD: Create Read Update Delete
ventana.title("CRUD Cursos")
ventana.geometry("720x600")

# Grid principal (Treeview)
tree = ttk.Treeview(ventana, columns=("Id", "Denominación", "CódigoInterno"), show="headings")
tree.heading("Id", text="Id")
tree.heading("Denominación", text="Denominación")
tree.heading("CódigoInterno", text="CódigoInterno")
tree.column("Id", width=10)
tree.column("Denominación", width=350)
tree.column("CódigoInterno", width=100)
tree.pack(pady=10, padx=10, fill="x")
tree.bind("<<TreeviewSelect>>", seleccionar_curso)

# Formulario de edición
frame = tk.Frame(ventana)
frame.pack(pady=10)

tk.Label(frame, text="Id:").grid(row=0, column=0, sticky="e")
entrada_id = tk.Entry(frame, state="disabled", width=10)
entrada_id.grid(row=0, column=1, sticky="w", padx=10, pady=2)

tk.Label(frame, text="Denominación:").grid(row=1, column=0, sticky="e")
entrada_denominacion = tk.Entry(frame, width=60)
entrada_denominacion.grid(row=1, column=1, sticky="w", padx=10, pady=2)

tk.Label(frame, text="Código Interno:").grid(row=2, column=0, sticky="e")
entrada_codigointerno = tk.Entry(frame, width=30)
entrada_codigointerno.grid(row=2, column=1, sticky="w", padx=10, pady=2)

tk.Label(frame, text="Código Externo:").grid(row=3, column=0, sticky="e")
entrada_codigoexterno = tk.Entry(frame, width=30)
entrada_codigoexterno.grid(row=3, column=1, sticky="w", padx=10, pady=2)

tk.Label(frame, text="Subvencionado:").grid(row=4, column=0, sticky="e")
combo_subvencionado = ttk.Combobox(frame, values=["Sí", "No"], state="readonly", width=10)
combo_subvencionado.grid(row=4, column=1, sticky="w", padx=10, pady=2)

tk.Label(frame, text="Horas:").grid(row=5, column=0, sticky="e")
entrada_horas = tk.Entry(frame, width=10)
entrada_horas.grid(row=5, column=1, sticky="w", padx=10, pady=2)

tk.Label(frame, text="Profesor:").grid(row=6, column=0, sticky="e")
datos_profesores = cargar_profesores()
valores_profesores = {nombre: id for id, nombre in datos_profesores}
combo_profesores = ttk.Combobox(frame, values=list(valores_profesores.keys()), state="readonly", width=30)
combo_profesores.grid(row=6, column=1, sticky="w", padx=10, pady=2)

tk.Label(frame, text="Aula:").grid(row=7, column=0, sticky="e")
datos_aulas = cargar_aulas()
valores_aulas = {nombre:id for id, nombre in datos_aulas}
combo_aulas = ttk.Combobox(frame, values=list(valores_aulas.keys()), state="readonly", width=60)
combo_aulas.grid(row=7, column=1, sticky="w", padx=10, pady=2)

# Formulario de botones
frameB = tk.Frame(ventana)
frameB.pack(pady=10)

# Botón para guardar
boton_guardar = tk.Button(frameB, text="Guardar Cambios", command=guardar_cambios, width=20, state="disabled")
boton_guardar.grid(row=0, column=0, padx=10)

# Botón para borrar
boton_borrar = tk.Button(frameB, text="Borrar Registro", command=borrar_registro, width=20, state="disabled")
boton_borrar.grid(row=0, column=1, padx=10)

# Botón para limpiar
boton_limpiar = tk.Button(frameB, text="Limpiar Formulario", command=limpiar_formulario, width=20)
boton_limpiar.grid(row=1, column=0, pady=10, padx=10)

# Botón para crear
boton_crear = tk.Button(frameB, text="Crear Nuevo", command=crear_nuevo, width=20)
boton_crear.grid(row=1, column=1, pady=10, padx=10)

# Cargar cursos al iniciar
cargar_cursos()

# Ejecutar la aplicación
ventana.mainloop()
def encontrar_rutas(x, y, ruta, rutas, obstaculos, visitados):
    # Si llegamos a la posición (0, 0), hemos encontrado un camino válido
    if x == 0 and y == 0:
        rutas.append(ruta)
        return
    
    # Si la posición actual es un obstáculo o ya fue visitada, no continuamos
    if (x, y) in obstaculos or (x, y) in visitados:
        return
    
    # Marcar la posición actual como visitada
    visitados.add((x, y))
    
    # Intentar mover hacia la izquierda (A) si es posible
    if x > 0:
        encontrar_rutas(x - 1, y, ruta + ['A'], rutas, obstaculos, visitados)
    
    # Intentar mover hacia abajo (D) si es posible
    if y > 0:
        encontrar_rutas(x, y - 1, ruta + ['D'], rutas, obstaculos, visitados)
    
    # Desmarcar la posición actual al finalizar la exploración
    visitados.remove((x, y))

def caminos(x, y, obstaculos):
    rutas = []
    visitados = set()  # Conjunto para evitar retroceder en caminos ya visitados
    encontrar_rutas(x, y, [], rutas, obstaculos, visitados)
    return rutas

# Ejemplo de obstáculo
obstaculos = {(0, 1), (2, 0)}

# Obtener todas las rutas
todas_las_rutas = caminos(3, 2, obstaculos)
for ruta in todas_las_rutas:
    print(ruta)



# Otra version de los movimientos
def caminos(m,n):
    ret = [[[],[0,0]]]
    for i in range(m):
        for j in range(n):
            print(f"[{i},{j}] - ret = {ret}")
            for cam, pos in ret.copy():
                if [i,j] == pos:
                    if j + 1 < n:
                        aux = cam.copy()
                        aux.append('D')
                        ret.append([aux,[i,j+1]])
                    if i + 1 < m:
                        aux = cam.copy()
                        aux.append('A')
                        ret.append([aux,[i+1,j]])
                    if i + 1 == m and j + 1 == n:
                        return ret
                    else:
                        ret.remove([cam,pos])

c = caminos(3,2)
print('')
print(c)

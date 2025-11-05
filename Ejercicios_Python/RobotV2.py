def caminos(filas, columnas):
    if filas < 2 or columnas < 2:
        return []

    pasos_abajo = filas - 1
    pasos_dcha  = columnas - 1
    res = []

    def robot(a, d, mov):
        if a == pasos_abajo and d == pasos_dcha:
            res.append(tuple(mov))
            return
        if d < pasos_dcha:
            mov.append('D')
            robot(a, d+1, mov)
            mov.pop()
        if a < pasos_abajo:
            mov.append('A')
            robot(a+1, d, mov)
            mov.pop()

    robot(0, 0, [])
    return res

c = caminos(3,2)
print(len(c))
print(c)
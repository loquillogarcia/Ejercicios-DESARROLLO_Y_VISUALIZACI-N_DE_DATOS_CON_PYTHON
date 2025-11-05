import random

# def sumalista(lista, num):
#     cont = max = 0
#     li = []
#     while(cont+num<=len(lista)):
#         print(f"{lista[cont:cont+num]} = {sum(lista[cont:cont+num])}")
#         if sum (lista[cont:cont+num]) > max:
#             max = sum(lista[cont:cont+num])
#             li = lista[cont:cont+num]
#         cont = cont + 1
#     return li

# lis = [x for x in range(1,31)]
# random.shuffle(lis)
# print(lis)
# print(sumalista(lis,5))


def sublista(lista):
    max_sublista = []
    actual = []

    for i in range(len(lista)):
        if not actual or lista[i] > actual[-1]:
            actual.append(lista[i])
        else:
            if len(actual) > len(max_sublista):
                max_sublista = actual
            actual = [lista[i]]
    
    # Por si la última sublista es la más larga
    if len(actual) > len(max_sublista):
        max_sublista = actual

    return max_sublista

# Crear y mezclar la lista
lis = [x for x in range(1, 31)]
random.shuffle(lis)
print("Lista original mezclada:")
print(lis)

# Buscar la sublista ascendente más larga
resultado = sublista(lis)
print("\nSublista ascendente más larga:")
print(resultado)


def sublistaDesc(lista):
    max_sublista = []
    actual = []
    for i in range(len(lista)):
        if not actual or lista[i] < actual[-1]:
            actual.append(lista[i])
        else:
            if len(actual) > len(max_sublista):
                max_sublista = actual
            actual = [lista[i]]

        if len(actual) > len(max_sublista):
            max_sublista = actual

    return max_sublista

# Crear y mezclar la lista
lis = [x for x in range(1, 31)]
random.shuffle(lis)
print("\nLista original mezclada:")
print(lis)

# Buscar la sublista ascendente más larga
resultado = sublistaDesc(lis)
print("\nSublista ascendente más larga:")
print(resultado)
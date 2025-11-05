import random as ran
import pandas as pd
import datetime as dt

lCursos = [f"Curso_{x}"for x in range(10)]
lAlumnos = [f"Alumno_{x}"for x in range(0,100)]
lHoras = [3,4,5]
# print(lCursos)
# print(lAlumnos)

lCombi = []
for x in range(1000000):
    rNum = ran.randint(0,9)
    lCombi.append([lCursos[rNum],lAlumnos[rNum*10+ran.randint(0,9)],ran.choice(lHoras)])
# print(f"len(lCombi) = {len(lCombi)}")
# print(lCombi[0:10])


dfCombi = pd.DataFrame(lCombi,columns=['curso','alumno','horas'])
dfCombi.sort_values(['curso','alumno'], inplace=True)
# print(dfCombi.head(150000))
# dfCombi.to_csv('c:/sqlite/databases/dfCombi.csv')

dNow = dt.datetime.now()
sCur = sAlu = ''
iCurCont = iAluCont = 0
for key, row in dfCombi.iterrows():
    if sCur != row['curso']:
        if sCur != '':
            print(f"{'-'*len('Total '+sCur)}\nTotal {sCur} {iCurCont}\n{'-'*len('Total '+sCur)}\n")
        sCur = row['curso']
        sAlu = ''
        iCurCont = iAluCont = row['horas']
        print(f"{sCur}\n{'-'*len(sCur)}")
    else:
        if sAlu != row['alumno']:
            if sAlu != '':
                print(f"{sAlu}: {iAluCont}")
            sAlu = row['alumno']
            iAluCont = row['horas']
        else:
            iAluCont += row['horas']
    iCurCont += row['horas']
if sCur != '':
    print(f"{'-'*len('Total '+sCur)}\nTotal {sCur} {iCurCont}\n{'-'*len('Total '+sCur)}\n")
print(f"Iterrows: {dt.datetime.now()-dNow}")


dNow = dt.datetime.now()
dfGrp = dfCombi.groupby(by=['curso','alumno']).sum()
for key, value in dfGrp.iterrows():
    print(f"{key[0]} - {key[1]}: {value[0]}")
dfGrp2 = dfCombi[['curso','horas']].groupby(by=['curso']).sum()
for key, value in dfGrp2.iterrows():
    print(f"{key}: {value['horas']}")
print(f" GroupBy: {dt.datetime.now()-dNow}")
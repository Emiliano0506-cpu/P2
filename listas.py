import os;os.system("cls")

#Ejemplo 1 Crear una lista de numeros e imprimir el contenido

numeros=[10,34,25,45]
print(numeros)

lista="["
for i in numeros:
    lista+=f"{i}, "
print(F"{lista.strip()}]")

lista="["
for i in range (0,len(numeros)):
    lista+=f"{numeros[i]}, "
print(f"{lista.strip()}]")

lista="["
lim=len(numeros)
contador=0
while contador<lim:
    lista+=f"{numeros[contador]}, "
    contador+=1
print(f"{lista.strip()}]")

resp="SI"
while resp=="SI":
    os.system("cls")
    numero=int(input("dame un numero  "))
    numeros.append(numero)
    resp=input("deseas otro: ").upper().strip()
for i in numeros:
    print(i)



#Ejemplo 2 Crear una lista de palabras y posteriormente buscar la coincidencia de una palabra 
palabras=["UTD", "segundo", "TI", "MTI"]

palabra=input("que palabra deseas buscar ").strip()


if palabra in palabras:
    print("SI!, :D encontre la palabra")
else:print("NO!, :( no encontre la palabara ")


#2DA FORMA
bandera=False
for i in palabras:
    if palabra==i:
        bandera=True
if bandera:print("encontre la palabra master")
else:print("no estaba master ")

#3er FORMA
bandera=False
for i in range (0,len(palabras)):
    if palabra==palabras[i]:
        bandera=True
if bandera:print("encontre la palabra master")
else:print("no estaba master ")
#Ejemplo 3 Añadir elementos a la lista

## 3ta forma


listas=[]
true=True
while true:
    listas.append(input("dame un valor para la lista ").upper().strip())
    true=input("desea añadir mas elementos a la lista Si/No").lower().strip()
    if true=="no":
       true=False
    
true="si"
while true=="si":
    listas.append(input("dame un valor para la lista ").upper().strip())
    true=input("desea añadir mas elementos a la lista Si/No").lower().strip()
    
print(listas)


#Ejemplo 4 Crear una lista multidimensional que permita almacenar el nombre y telefono de una agenda


agenda=[
        ["carlos","6181234567"],
        ["alberto","6181225382"],
        ["martin", "6181231223"]
    ]

for i in agenda:
    print(i)

for r in range(0,3):
    for c in range(0,2):
        print(agenda[r][c])
    
lista=""
for r in range(0,3):
    for c in range(0,2):
        lista+=f" {agenda[r][c]}: "
    listas+= "\n"
print(lista )
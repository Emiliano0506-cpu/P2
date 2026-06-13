import os;os.system("cls")
"""  
 List (Array)
 son colleciones o conjunto de datos/valores bajo un mismo nombre, para acceder a los valores se hace con un indice numerico 

 Nota: sus valores si son modificables

 La lista es una colección ordenada y modificable. Permite miembros duplicados.

"""
paises=["mexico","canada", "EUA", "mexico", "brasil"]
numeros=[23,45,8,24,10,100,200,0,-1,-10,23,24,8,23,50]
varios=["hola", 3.1416,True, ]
vacia=[]
#Funciones más comunes en las listas
#Imprimir el contenido de una lista

print(paises)
print(numeros)
print(varios)
print(vacia)
print(paises[1])

#Recorrer la lista 
#1er forma 

for i in paises:
    print(i)

# #2do forma 

for i in range (0,len(paises)):
    print (paises[i])

#ordenar elementos de una lista
print("")
paises.sort()
print(paises)



#dar la vuelta a una lista
paises.reverse()
print(paises)



#Agregar, insertar, Añadir un elemento a una lista
#1er forma 

paises.append("honduraS")
print(paises)
#2da forma
paises.insert(1,"Colombia")
print(paises)


paises.insert(8,"australia")
print(paises)
#Eliminar, borrar, suprimir, un elemento de una lista
#1er forma
paises.pop(4)
print(paises)
#2da forma 
paises.remove("mexico")
print(paises)


#Buscar un elemento dentro de la lista
if "colombia" in paises:
    print("esta colombia")
else: print("no esta colombia")
#Contar el numeros de veces que aparece un elemento dentro de una lista
print(numeros)
num=int(input("teclea un numero: "))
cuantos=numeros.count(num)
print(f"el numero de veces que aparece {num} es de: {cuantos}")
#Conocer la posicion o indice en el que se encuentra un elemento de la lista
posicion=numeros.index(23)
print(f"la poscion es {posicion}")

#Unir el contenido de una lista dentro de otra lista
numeros2=[500,100,45,7,10]

numeros.extend(numeros2)
print(numeros)

#Crear a partir de las listas de numeros 1 y 2 un resultante y mostar el contenid ordenado descendentemente
suma=0
for i in range (0,len(numeros)):
    suma=suma+numeros[i]
numeros.sort()
numeros.reverse()
print(numeros)
print(f"total de suma {suma}")
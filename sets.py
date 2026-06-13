import os;os.system("cls")
"""
 Sets.- 
  Es un tipo de datos para tener una coleccion de valores pero no tiene ni indice ni orden

  Set es una colección desordenada, inmutable* y no indexada. No hay miembros duplicados.
"""


set1={"python","SQL","estructurado"}
print(set1)

for i in set1:
  print(i)

set2={"hola", True,33.1416}
print(set2)

set3={"",}
print(set3)

set3.add("Hola")
print (set3)
set3.add(3)
set3.add("3")
print(set3)

set3.pop()
print(set3)

set3.clear()
print(set3)

print(set2)
set2_resp=set2.copy()
set2.clear()
print(F"{set2}\n{set2_resp}")


lista=[10,9,8.5,10,8,5,7]
print(lista)
conjunto=set
#ejemplo Crear un programa que solicite los email de los alumnos de la UTD almacenar en una lista y posteriormente mostrar en pantalla los email sin duplicados
os.system("Cls")
resp="s"
list_email=[]
while resp== "s":
  list_email.append(input("correo electronico de los alumnos:  "))
  resp=input("otra estudiante s/n: ").lower().strip()
set_email=set(list_email)

print(set_email)

#Solucion 1


resp=True
list_email=[]
resp="S"
while resp=="S":
  list_email.append(input("correo electronico de los alumnos:  "))
  resp=input("otra estudiante s/n: ").upper().strip()

print(list_email)
set_email=set(list_email)
print(set_email)


#Solucion 2
resp=True
list_email=[]
while resp:
  list_email.insert(0,(input("correo electronico de los alumnos:  ")))
  resp=input("otra estudiante s/n: ").lower().strip()
  if resp== "n":
    resp=False
print(list_email)
set_email=set(list_email)
license=list(set_email)
print(set_email)


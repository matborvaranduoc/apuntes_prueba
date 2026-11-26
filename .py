lista =[]
lista.append("Elemento1")
lista.append("Elemento2")
lista.append("Elemento3")

print(lista)

lista.pop(0) #Eliminar

print(lista)

indice = 0
busqueda = input("ingrese valor a buscar\n") #Busqueda
tamanio = len(lista)
while(indice < tamanio):
    if(lista[indice] == busqueda):#Busqueda
        print("Existe el elemento")#Busqueda
    indice = indice +1

lista[0] == "Elemento nuevo" #Actualizar
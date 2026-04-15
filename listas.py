listado = ["Ricardo", "Angela"]
nombre = input(" INGRESE EL NOMBRE: ")
if nombre in listado:
    print("Nombre encontrado.")
else:
    listado.append(nombre)
    print("Nombre agregado")

print("Total de Nombres: " + str(len(listado)))

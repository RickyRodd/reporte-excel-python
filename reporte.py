import openpyxl

libro = openpyxl.load_workbook("ventas.xlsx")
hoja = libro.active

total_ventas = 0
mayor_venta = 0
mejor_cliente = ""

print("===========================")
print("     REPORTE DE VENTAS     ")
print("===========================")

for fila in hoja.iter_rows(min_row=2, values_only=True):
    nombre = fila[0]
    producto = fila[1]
    cantidad = fila[2]
    precio = fila[3]
    subtotal = cantidad * precio
    total_ventas += subtotal

    if subtotal > mayor_venta:
        mayor_venta = subtotal
        mejor_cliente = nombre

    print(nombre + " | " + producto + " | $" + str(subtotal))

print("===========================")
print("Total ventas: $" + str(total_ventas))
print("Mejor cliente: " + mejor_cliente + " ($" + str(mayor_venta) + ")")

with open("reporte.txt", "w") as archivo:
    archivo.write("===========================\n")
    archivo.write("     REPORTE DE VENTAS     \n")
    archivo.write("===========================\n")
    archivo.write("Total ventas: $" + str(total_ventas) + "\n")
    archivo.write("Mejor cliente: " + mejor_cliente + " ($" + str(mayor_venta) + ")\n")

print("\nReporte guardado en reporte.txt")
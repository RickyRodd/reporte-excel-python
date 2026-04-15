valor = int(input(" Ingrese valor: "))
descuento = int(input( " Ingrese descuento: "))

def calcular_descuento(a, b):
    return (a /100) * b

resultado = calcular_descuento(valor, descuento)
print(" Valor total es: " + str(valor))
print(" Descuento: " + str(resultado))
print(" Valor final: " + str(valor - resultado))
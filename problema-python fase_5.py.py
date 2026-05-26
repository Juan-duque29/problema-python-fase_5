#matriz de productos

menu = [
    ["Hamburguesa","comida rapida",12000],
    ["Pizza","comida rapida",18000],
    ["Ensalada","saludable",10000],
    ["Jugo natural","bebidadas",8000],
    ["cafe","bebidas",5000],
    ["salmon","gourmet",25000]
]

#parametros de la promocion   
categoria_objetivo="comida rapida"
umbral_precio=15000

#funcion para calcular el precio final 
def calcular_precio_final(categoria,precio):
    if categoria ==categoria_objetivo and precio>umbral_precio:
        descuento=precio*0.15
        return precio-descuento
    else:
        return precio

#mostrar resultados 
print("-----MENU DEL RESTAURANTE----\n")

for producto in menu:
    nombre=producto[0]
    categoria=producto[1]
    precio_base=producto[2]

    precio_final=calcular_precio_final(categoria,precio_base)


    print(f"producto:{nombre}")
    print(f"categoria:{categoria}")
    print(f"precio base:${precio_base}")
    print(f"precio final:${precio_final:2f}")
    
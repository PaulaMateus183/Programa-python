
# PROBLEMA 2: PROMOCIONES EN EL MENU DE UN RESTAURANTE

# 1. Crear la matriz con los productos del restaurante
# Formato: [Nombre del producto, Categoria, Precio base]

menu = [
    ["Hamburguesa", "Platos fuertes", 30000],
    ["Pizza familiar", "Platos fuertes", 45000],
    ["Perro caliente", "Comidas rapidas", 18000],
    ["Limonada", "Bebidas", 8000],
    ["Pasta especial", "Platos fuertes", 35000],
    ["Ensalada", "Entradas", 15000],
    ["Jugo natural", "Bebidas", 10000],
    ["Pollo a la plancha", "Platos fuertes", 28000]
]

# 2. Definir las condiciones de la promocion
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 25000
DESCUENTO = 0.15


# 3. Funcion para calcular el precio final
def calcular_precio_final(producto):

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Verificar si el producto cumple las condiciones
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:

        descuento = precio_base * DESCUENTO
        precio_final = precio_base - descuento

    else:
        precio_final = precio_base

    return precio_final


# 4. Mostrar los resultados de la promocion
print("==========================================")
print("       MENU DEL RESTAURANTE")
print("==========================================")
print("Categoria con promocion:", CATEGORIA_OBJETIVO)
print("Descuento aplicado:", DESCUENTO * 100, "%")
print("Umbral de precio: $", UMBRAL_PRECIO)
print("------------------------------------------")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(producto)

    print("\nProducto:", nombre)
    print("Categoria:", categoria)
    print("Precio base: $", format(precio_base, ","))
    print("Precio final: $", format(precio_final, ","))

    if precio_final < precio_base:
        print("Promocion aplicada: 15% de descuento")
    else:
        print("Promocion aplicada: No")

    print("------------------------------------------")

print("\nProceso finalizado correctamente.")
"""Empezamos dificil 👍❤️ 😭😭 """

ventas = [
    {"fecha": "2024-01-01", "producto": "Figura de Atsushi Nakajima", "cantidad": 3, "precio": 49.90},
    {"fecha": "2024-01-02", "producto": "Poster de Osamu Dazai", "cantidad": 5, "precio": 19.90},
    {"fecha": "2024-01-03", "producto": "Llavero de Ryunosuke Akutagawa", "cantidad": 2, "precio": 14.50},
    {"fecha": "2024-01-04", "producto": "Polera de Chuya Nakahara", "cantidad": 4, "precio": 59.90},
    {"fecha": "2024-01-05", "producto": "Taza de Ranpo Edogawa", "cantidad": 6, "precio": 24.90},
    {"fecha": "2024-01-06", "producto": "Figura de Fyodor Dostoyevsky", "cantidad": 2, "precio": 69.90},
    {"fecha": "2024-01-07", "producto": "Poster de Dazai (Beast)", "cantidad": 3, "precio": 29.90},
    {"fecha": "2024-01-08", "producto": "Figura de Mori Ougai", "cantidad": 1, "precio": 79.90},
    {"fecha": "2024-01-09", "producto": "Cuaderno de Doppo Kunikida", "cantidad": 5, "precio": 34.90},
    {"fecha": "2024-01-10", "producto": "Sticker de Kenji Miyazawa", "cantidad": 10, "precio": 5.90},
    {"fecha": "2024-01-11", "producto": "Llavero de Yosano Akiko", "cantidad": 4, "precio": 15.90},
    {"fecha": "2024-01-12", "producto": "Poster de Francis Fitzgerald", "cantidad": 2, "precio": 22.90}
]

for venta in ventas:
    print(venta)

for venta in ventas:
    print(venta["producto"])

total_ingresos = 0

for venta in ventas:
    total_ingresos += venta["cantidad"] * venta["precio"]

print("Ingresos totales:", total_ingresos)

ventas_por_producto = {}

for venta in ventas:
    producto = venta["producto"]
    cantidad = venta["cantidad"]

    if producto in ventas_por_producto:
        ventas_por_producto[producto] += cantidad
    else:
        ventas_por_producto[producto] = cantidad

print(ventas_por_producto)

#Crea un diccionario vacio al cual relleno el producto y cantidad si el producto
# ya existe en el diccionario le sumo la cantidad, si no existe lo creo con la cantidad del producto 
# hasta terminar toda la lista ventas.

precios_por_producto = {}

for venta in ventas:
    producto = venta["producto"] #mientras venta sea hasta ventas añado producto
    cantidad = venta["cantidad"] # cantidad y precio pero si el producto
    precio = venta["precio"] # ya existe en el diccionario le sumo la cantidad, 
    #si no existe lo creo con la cantidad del producto
 
    if producto in precios_por_producto:
        suma_actual, cant_actual = precios_por_producto[producto]
        precios_por_producto[producto] = (
            suma_actual + precio * cantidad,
            cant_actual + cantidad
        )
    else:
        precios_por_producto[producto] = (
            precio * cantidad,
            cantidad
        )

print("\n=== RESUMEN DE PRODUCTOS ===\n")

for producto, (suma, cantidad) in precios_por_producto.items():
    print(f"Producto: {producto}")
    print(f"  Total generado: S/ {suma}")
    print(f"  Cantidad vendida: {cantidad}")
    print("-" * 40)
    
    
    print("\n=== PROMEDIO POR PRODUCTO ===\n")  # utiliza  los datos de  precios_por_producto
    #para calcular el promedio de cada producto dividiendo la suma total por la cantidad vendida, 
    # y luego imprime el resultado formateado a dos decimales  2f .

for producto, (suma, cantidad) in precios_por_producto.items():
    promedio = suma / cantidad
    print(f"{producto} → Precio promedio: S/ {promedio:.2f}")


ingresos_por_dia = {}

for venta in ventas:
    fecha = venta["fecha"]
    ingreso = venta["cantidad"] * venta["precio"]

    if fecha in ingresos_por_dia:
        ingresos_por_dia[fecha] += ingreso
    else:
        ingresos_por_dia[fecha] = ingreso

print("\n=== INGRESOS POR DÍA ===\n")

for fecha, total in ingresos_por_dia.items():
    print(f"{fecha} → S/ {total:.2f}") #se usa f-string para formatear la salida, 
    #mostrando la fecha y el total de ingresos con dos decimales.

ingresos_por_dia = {}

for venta in ventas:
    fecha = venta["fecha"]
    ingreso = venta["cantidad"] * venta["precio"]

    if fecha in ingresos_por_dia:
        ingresos_por_dia[fecha] += ingreso
    else:
        ingresos_por_dia[fecha] = ingreso

for fecha, total in ingresos_por_dia.items():
    print(f"{fecha} → S/ {total:.2f}")

resumen_ventas = {}

for venta in ventas:
    producto = venta["producto"]
    cantidad = venta["cantidad"]
    precio = venta["precio"]
    ingreso = cantidad * precio

    if producto in resumen_ventas:
        resumen_ventas[producto]["cantidad_total"] += cantidad
        resumen_ventas[producto]["ingresos_totales"] += ingreso
    else:
        resumen_ventas[producto] = {
            "cantidad_total": cantidad,
            "ingresos_totales": ingreso,
            "precio_promedio": 0  # se calcula luego
        }

# calcular precio promedio
for producto in resumen_ventas:
    total = resumen_ventas[producto]["ingresos_totales"]
    cantidad = resumen_ventas[producto]["cantidad_total"]
    resumen_ventas[producto]["precio_promedio"] = total / cantidad

print("\n=== RESUMEN DE VENTAS ===\n")

for producto, datos in resumen_ventas.items():
    print(f"{producto}")
    print(f"  Cantidad total: {datos['cantidad_total']}")
    print(f"  Ingresos totales: S/ {datos['ingresos_totales']:.2f}")
    print(f"  Precio promedio: S/ {datos['precio_promedio']:.2f}")
    print("-" * 40)
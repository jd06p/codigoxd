productos = [
]

while True:
    try:
        print("*"*45)
        print("Almacenamiento de productos")
        print("1- Ingreso de productos")
        print("2- Modificar el Stock")
        print("3- Mostrar productos")
        print("4- Borrar productos")
        print("5- Salir")
        opcion=int(input("Ingrese una opción: "))
        if opcion == 1:
            while True:
                    print("Ingreso de productos")
                    nombre = input("Ingrese el nombre del producto: ").capitalize()
                    if nombre == "" or nombre==" ":
                        print("Error: El nombre del producto no puede estar vacío")
                    elif nombre in [str, float]:
                        print("Error: El nombre del producto no puede ser un número")
                    elif nombre in [p["nombre"] for p in productos]:
                        print("Error: El nombre del producto no puede ser el mismo que el de otro producto")
                    else:
                        break

            while True:
                try:
                    stock = int(input("Ingrese el stock del producto: "))
                    if stock < 0:
                        print("Error: El stock no puede ser negativo")
                    else:
                        break
                except:
                    print("Error: Ingrese un número válido para el stock")

            while True:
        


        elif opcion == 2:
            while True:
                try:
                    print("Modificar el Stock")
                    nombre = input("Ingrese el nombre del producto a modificar: ").capitalize()
                    stock = int(input("Ingrese el nuevo stock del producto: "))
                    precio = float(input("Ingrese el nuevo precio del producto: "))
                    encontrado = False
                    for producto in productos:
                        if producto['nombre'] == nombre:
                            producto['stock'] = stock
                            producto['precio'] = precio
                            print("Producto modificado correctamente")
                            encontrado = True
                            break
                    if not encontrado:
                        print("Producto no encontrado")
                    break
                except:
                    print("Error: Ingrese valores válidos")

        elif opcion == 3:
            while True:
                try:
                    print("Mostrar productos:")
                    print("")
                    for producto in productos:
                        print(f"Producto: {producto['nombre']}, Stock: {producto['stock']}, Precio: {producto['precio']}")
                        print()
                    break
                except:
                    print("Error: No se pudo mostrar los productos")

        elif opcion == 4:
            while True:
                try:
                    nombre=input("Ingrese el nombre del producto a borrar: ").capitalize()
                    for producto in productos:
                        if producto["nombre"] == nombre:
                            productos.remove(producto)
                            print("Producto borrado correctamente")
                            break
                    else:
                        print("Producto no encontrado")
                    break
                except:
                    print("Error: Ingrese valores válidos")

        elif opcion==5:
            print("Saliendo...") 
            break
    except:
        print("Error: Ingrese una opción válida")
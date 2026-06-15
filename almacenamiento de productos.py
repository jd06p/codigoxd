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
                try:
                    print("Ingreso de productos")
                    nombre = input("Ingrese el producto a registrar: ").strip().capitalize()
                    if nombre == "" or " "in nombre:
                        print("Error: El nombre del producto no puede estar vacío o tener espacios.")
                    elif nombre.replace('.', '', 1).isdigit():
                        print("Error: El nombre del producto no puede ser un número")
                    elif nombre in [p["Nombre"] for p in productos]:
                        print("Error: El nombre del producto ya existe")
                    else:
                        break
                except:
                    print("Error: Ingrese un nombre válido para el producto")
            

            while True:
                try:
                    stock=int(input("Ingrese el stock del producto: "))
                    if stock < 0:
                        print("Error: El stock no puede ser negativo")
                    else:
                        break
                except ValueError:
                    print("Error: Ingrese un número válido para el stock")
            
            while True:
                try:
                    precio=float(input("Ingrese el precio del producto: "))
                    if precio < 0:
                        print("Error: El precio no puede ser negativo")
                    else:
                        productos.append({"Nombre": nombre, "Stock": stock, "Precio": precio})
                        print("Producto agregado correctamente")
                        break
                except ValueError:
                    print("Error: Ingrese un número válido para el precio")

        elif opcion == 2:  
            while True:
                try:
                    print("Modificar el Stock")
                    nombre = input("Ingrese el nombre del producto a modificar: ").capitalize()
                    stock = int(input("Ingrese el nuevo stock del producto: "))
                    precio = float(input("Ingrese el nuevo precio del producto: "))
                    encontrado = False
                    for producto in productos:
                        if producto['Nombre'] == nombre:
                            producto['Stock'] = stock
                            producto['Precio'] = precio
                            print("Producto modificado correctamente")
                            encontrado = True
                            break
                    if not encontrado:
                        print("Producto no encontrado")
                    break
                except:
                    print("Error: Ingrese valores válidos")

        elif opcion == 3:
            print("Historial de Productos:")
            for producto in productos:
                print(f"Nombre: {producto['Nombre']}, Stock: {producto['Stock']}, Precio: {producto['Precio']}")

        elif opcion == 4:
            while True:
                try:
                    nombre=input("Ingrese el nombre del producto a borrar: ").capitalize()
                    for producto in productos:
                        if producto["Nombre"] == nombre:
                            productos.remove(producto)
                            print("Producto borrado correctamente")
                            break
                    else:
                        print("Producto no encontrado")
                    break
                except ValueError:
                    print("Error: Ingrese valores válidos")

        elif opcion==5:
            print("Saliendo...") 
            break
    except ValueError:
        print("Error: Ingrese una opción válida")
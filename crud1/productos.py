
productos = []
contador_id = 1

def menu():
    while True:
            print("\n--- CRUD DE USUARIOS ---")
            print("1. Crear usuario")
            print("2. Listar usuarios")
            print("3. Actualizar usuario")
            print("4. Eliminar usuario")
            print("5. Salir")

            opcion = input('Elije la opcion que deseas: ')

            if opcion == "1":
                crear_productos()
            elif opcion == "2":
                listar_productos()
            elif opcion == "3":
                actulizar_producto()
            elif opcion == "4":
                eliminar_producto()
            elif opcion == "5":
                print("saliendo del programa") 
                break
            else:
                print("Opcion no es valida")


def crear_productos():

    global contador_id
    nombre = input("Nombre: ")
    precio = float(input("Precio: "))
    stock = int(input("Stock: "))

    producto = {
        "id": contador_id,
        "nombre" : nombre,
        "precio" : precio,
        "stock" : stock
    }

    productos.append(producto)
    contador_id += 1
    print("Usuario creado correctamente")


def listar_productos():
    
    if len(productos) == 0:
        print("No existen productos registrados")
    for producto in productos:
        print(f" ID: {producto['id']} | Nombre: {producto['nombre']} | Precio: {producto['precio']} | Stock: {producto['stock']}")

def buscar_por_id(id_producto):
        for producto in productos:
             if  producto["id"] == id_producto:
                  return productos
        return None     

def actulizar_producto():
     
     id_producto = int(input("Ingrese el ID del producto que desea actualizar: "))

     producto = buscar_por_id(id_producto)

     if producto is None:
        print("Producto no existe")

     nuevo_nombre = input(f"Nuevo nombre ({producto['nombre']}):")
     nuevo_precio = input(F"Nuevo precio ({producto['precio']}):")
     nuevo_stock = input(f"Nuevo stock ({producto['stock']}):")

     if nuevo_nombre != "":
          producto["nombre"] = nuevo_nombre
     if nuevo_precio != "":
          producto['precio'] = nuevo_precio
     if nuevo_stock != "":
          producto['stock'] = nuevo_stock       

     print("Usuario actulizado exitosamente")

def eliminar_producto():
    id_producto = int(input("Ingrese el ID del producto que desea eliminar"))

    producto = buscar_por_id(id_producto)
    
    if producto is None:
         print("el producto no existe")
         return 
    
    productos.remove(producto)
    print("el producto a sido eliminado con exito")



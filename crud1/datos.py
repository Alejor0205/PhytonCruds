usuarios = []
contador_id = 1

def crear_usuario():
    global contador_id
    nombre = input('Nombre: ')
    email = input('Email: ')

    usuario = {
        "id": contador_id,
        "nombre": nombre,
        "email": email
    }

    usuarios.append(usuario)
    contador_id += 1
    print("Usuario creado correctamente")

def listar_usuarios():
    if len(usuarios) == 0:
        print("No hay usuarios registrados")
        return
    
    for usuario in usuarios:
        print(f"ID: {usuario['id']} | Nombre: {usuario['nombre']} | Email: {usuario['email']} ")

def buscar_ususario_por_id(id_usuario):
    for usuario in usuarios:
        if usuario["id"] == id_usuario:
            return usuario

    return None

def actulalizar_usuario():
    id_usuario = int(input("Ingrese el ID del usuario a actualizar: "))
    
    usuario = buscar_ususario_por_id(id_usuario)

    if usuario is None:
        print( "Usuario no encotrado")
        return
    
    nuevo_nombre = input(f"Nuevo nombre ({usuario['nombre']}):" )
    nuevo_email = input(f"Nuevo email ({usuario['email']}): ")

    if nuevo_nombre != "":
        usuario['nombre'] = nuevo_nombre
    if nuevo_email != "":
        usuario['email'] = nuevo_email    

    print("Usuario actualizado correctamente")

def eliminar_usuario():
    id_usuario = int(input("Ingrese el ID del usuario que va eliminar: "))

    usuario = buscar_ususario_por_id(id_usuario)   
    
    if usuario is None:
        print('Usuario no encontrado')
        return 

    usuarios.remove(usuario)
    print("Usuario eliminado correctamente.")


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
                crear_usuario()
            elif opcion == "2":
                listar_usuarios()
            elif opcion == "3":
                actulalizar_usuario()
            elif opcion == "4":
                eliminar_usuario()
            elif opcion == "5":
                print("saliendo del programa") 
                break
            else:
                print("Opcion no es valida")

menu()

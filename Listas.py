def agregar_clientes(lista_clientes, nombre):
    if isinstance(nombre, str) and 2 <= len(nombre) <=50:
        lista_clientes.append(nombre.title())
        print(f"Cliente agregado: {nombre.title()}")
    else:
        print("Nombre de cliente invalido debe tener entre 2 a 50 caracteres")
def mostrar_clientes(listas_clientes):
    for clientes in listas_clientes:
        print(f"-> {clientes}")
def modificar_cliente(lista_clientes, indice, nuevo_nombre):
    if not isinstance(nuevo_nombre, str) and 2 <= len(nuevo_nombre) <= 50:
        print("Nombre de cliente invalido debe tener entre 2 a 50 caracteres")
        return
    if 0 <= indice < len(lista_clientes):
        nombre_original = lista_clientes[indice]
        lista_clientes[indice] = nuevo_nombre.title()
        print(f"El cliente {nombre_original} fue reemplazado por: {nuevo_nombre.title()}")
    else:
        print("No se encontro el dato, numero de la lista erroneo")
def borrar_cliente(lista_clientes, indice):
    if 0 <= indice < len(lista_clientes):
        borrar = lista_clientes.pop(indice)
        print(f"El cliente {borrar}, se borro de la lista clientes.")
    else:
        print("No se encontro el cliente, cliente no borrado de la lista.")
def main():
    clientes = ["hugo","paco","luis","myninnie"]
    print("Clientes actuales")
    mostrar_clientes(clientes)
    agregar_clientes(clientes, "alexander")
    mostrar_clientes(clientes)
    modificar_cliente(clientes,1, "diego")
    mostrar_clientes(clientes)
    borrar_cliente(clientes, 3)
    
    
    
    
    
    
    
    
    
if __name__ == "__main__":
    main()
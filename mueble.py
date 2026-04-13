def agregar_muebles(lista_muebles, nombre):
    if isinstance(nombre, str) and 2 <= len(nombre) <=50:
        lista_muebles.append(nombre.title())
        print(f"Mueble agregado: {nombre.title()}")
    else:
        print("Nombre del mueble invalido debe tener entre 2 a 50 caracteres")
def mostrar_muebles(listas_muebles):
    for muebles in listas_muebles:
        print(f"-> {muebles}")
def modificar_muebles(lista_muebles, indice, nuevo_muebles):
    if not isinstance(nuevo_muebles, str) and 2 <= len(nuevo_muebles) <= 50:
        print("Nombre de cliente invalido debe tener entre 2 a 50 caracteres")
        return
    if 0 <= indice < len(lista_muebles):
        nombre_original = lista_muebles[indice]
        lista_muebles[indice] = nuevo_muebles.title()
        print(f"El mueble {nombre_original} fue reemplazado por: {nuevo_muebles.title()}")
    else:
        print("No se encontro el dato, numero de la lista erroneo")
def borrar_muebles(lista_muebles, indice):
    if 0 <= indice < len(lista_muebles):
        borrar = lista_muebles.pop(indice)
        print(f"El muebles {borrar}, se borro de la lista muebles.")
    else:
        print("No se encontro el cliente, cliente no borrado de la lista.")
def main():
    muebles = ["silla","sala","armario","escritorio"]
    print("Muebles actuales")
    mostrar_muebles(muebles)
    agregar_muebles(muebles, "camarote")
    mostrar_muebles(muebles)
    modificar_muebles(muebles,2, "mesa de noche")
    mostrar_muebles(muebles)
    borrar_muebles(muebles, 4)
    
    
    
    
    
    
    
    
    
if __name__ == "__main__":
    main()
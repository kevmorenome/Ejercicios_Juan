"""nombre = ["Andres", 170, 20, "Tunjuelito"]

for name in nombre:
    print(name)"""
    
"""import random

nombres = ["Kelly", "Cristian", "Nelson", "Sra paka", "Ñaño", "Sebastian"]

nombre_secreto = random.choice(nombres)

print("ADIVINA EL CHATO")

print("=====ADIVINA EL CHATO=====")
print("Tiene 3 intentos de vida...")

vidas = 3
while vidas > 0:
    for nombre in nombres:
        print(nombre)
        
    intento = input("Ingrese el nombre del chato: ")
    if intento.lower() == nombre_secreto.lower():
        print("CHATO ganaste, Adivinaste el nombre...")
        break
    else:
        vidas -=1
        print("Error crítico, el nombre del chato no es. Intentos restantes:", vidas)
        
if vidas == 0:
     print("PAILAS, PERDISTE EL NOMBRE ERA: ", nombre_secreto)"""
    
#Funciones que utilizaremos
#len() -> cuenta las instancias dentro de la lista
#append() Añade datos a la lista
#tittle() coloca el primer caracter en mayuscula ej, carlos - Carlos
#pop() Elimina un dato de la lista

#Agregar nuevos clientes
def agregar_cliente(lista_clientes, nombre):
    #Vrificamos la longitud con len()
    if isinstance(nombre, str) and 2 <= len(nombre) <= 50:
        lista_clientes.append(nombre.title())
        print(f"Cliente agregado: {nombre.title()}")
    else: 
        print("Nombre del cliente es invalido debe tener entre 2 y 50 caracteres")
        
def mostrar_clientes(lista_clientes):
    for cliente in lista_clientes:
        print(f"-{cliente}")
        
def modificar_cliente(lista_clientes, indice, nuevo_nombre):
    if  not isinstance(nuevo_nombre, str) and 2 <= len(nuevo_nombre) <= 50:
        print("Nombre del cliente invalido debe tener entre 2 y 50 caracteres")
        return
    if 0 <= indice <= len(lista_clientes):
        original = lista_clientes[indice]
        lista_clientes [indice] = nuevo_nombre.title()
        print(f"El cliente {original} fue modificado por: {nuevo_nombre.title()}") 
        
    else:
        print("No existe el cliente en la lista")
        
#Eliminar un cliente
def eliminar_cliente(lista_clientes, indice):
    if 0 <= indice <=len(lista_clientes):
        eliminado = lista_clientes.pop(indice) #elimina el cliente de acuerdo al numero de indice
        print(f"Cliente eliminado{eliminado}")
    else:
        print("Ese cliente no existe en nuestro sistema")

def main(): 
    clientes = ["Kelly", "Cristian", "Nelson", "Sra paka", "Ñaño", "Sebastian"]
    print("Clientes activos")
    mostrar_clientes(clientes)
    agregar_cliente(clientes,"alejandro")
    print("Clientes activos")
    mostrar_clientes(clientes)
    modificar_cliente(clientes,4,"Gabriela")
    mostrar_clientes(clientes)
if __name__ == "__main__":
    main()
    
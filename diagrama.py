class Libro: 
    def __init__(self, titulo, precio): #Constructor
        self.__titulo = titulo  #Atributos
        self.__precio = precio

    def get_precio(self):  #Metodo devolver el valor contennido en el atributo precio
        return self.__precio
    
    def set_precio(self, nuevo_precio): #Metodo set para modificar el precio o se actualiza
        if isinstance(nuevo_precio, (int,float))and nuevo_precio < 0: 
            self.__precio = nuevo_precio
        else: 
            print("El precio debe ser un numero positivo")

    def mostrar_informacion (self):
        print(f"Titulo: {self.__titulo}")
        print (f"Precio actual: { self.__precio:,.2f}")

def main ():
    print("\nSISTEMAS DE LIBROS\n")
    libro1 = Libro("Python ADSO", 120000)
    libro2 = Libro("Java ADSO", 100000)
    libro1.mostrar_informacion()

    print("Los datos de los libros")
    print("Los datos de libro 1 son \n")
    libro1.mostrar_informacion ()

#Vamos a mostrar el precio actual del libro 1
    print ("\n El precio actual del libro 1 es: " , libro1.get_precio())
    print("Modificacion del precio del libro 1")
    libro1.set_precio(-15000)
    libro1.set_precio(15000)
    print ("\n El precio actual del libro 1 es: " , libro1.get_precio())
    print ("Los datos nuevo del libro 1 son: \n")
    libro1.mostrar_informacion()
    print("\n FIN DEL PROGRAMA LIBRO :)" )
if __name__ == "__main__":
         
        main ()

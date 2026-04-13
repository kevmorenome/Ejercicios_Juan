
"""class Vehiculo: #Clase padre
    def mover(self):
        print("El vehiculo se mueve")
        
class Carro(Vehiculo):#Clase hija
    pass

def main():
   vehiculo1 = Vehiculo()
   vehiculo1.mover()
   Carro1 = Carro()
   print("El carro hereda el metodo del vehiculo")
   Carro1.mover
    

if __name__ == "__main__":
    main ()"""
    
    

"""class Empleado:
    def trabajar(self):
        print("El empleado realiza tareas de su contrato laboral")
class Gerente (Empleado):
    def trabajar(self):
        print("El Gerente es el que lidera el equipo de trabajo")
def main():
    Empleado1 = Empleado()
    Empleado1.trabajar()
    print("\nCreo al gerente 1 y esta ya sobree escribe el metodo trabajar del padre")
    Gerente1 = Gerente()
    Gerente1.trabajar()
if __name__=="__main__":
    main()"""
    
"""class Animales:
    def sonido(self):
        print("El animal hace un sonido")
        
class Gato(Animales):
    def sonido(self):
        print("El gato esta maullando")
class Perro(Animales):
    def sonido(self):
        print("El perro esta ladrando")
class Leon(Animales):
    def sonido(self):
        print("El leon esta rugendo")
class Aguila(Animales):
    def sonido(self):
        print("El aguila esta chillando")
def main():
    animal1 = Animales()
    animal1.sonido()
    Gato1 = Gato()
    Gato1.sonido()    
    Perro1 = Perro ()
    Perro1.sonido()
    Leon1 = Leon()
    Leon1.sonido()
    Aguila1 = Aguila()
    Aguila1.sonido()
    
if __name__ == "__main__":
    main()"""
    
"""class Vehiculo:
    def mover(self):
        print("El vehiculo se esta moviendo\n")
class Carro(Vehiculo):
    def mover(self):
        print("El carro se esta moviendo\n")
class Avion(Vehiculo):
    def mover(self):
        print("El avion esta volando\n")
class Submarino(Vehiculo):
    def mover(self):
        print("El submarino esta buceando\n")
def main():
    Vehiculo1 = Vehiculo()
    Vehiculo1.mover()
    Carro1 = Carro()
    Carro1.mover()
    Avion1 = Avion()
    Avion1.mover()
    Submarino1 = Submarino()
    Submarino1.mover()
    
if __name__ == "__main__":
    main()"""
"""class Padre:
    def __init__(self, mensaje):
        self.mensaje = mensaje
class Hijo(Padre):
    def __init__(self, mensaje, nombre):
        super().__init__(mensaje)
        self.nombre = nombre
def main():
    Padre1 = Padre("Sor el papa")
    print(Padre1.mensaje)
    Hijo1 = Hijo("Soy el hijo utilizo la variable del padre","Jose")
    print(Hijo1.mensaje,Hijo1.nombre)
    print(Hijo1.nombre)
    
if __name__ == "__main__":
    main()"""
    
class Empleado:
    def ___init___(self, nombre, salario):
        self.nombre = nombre
        self.salario = salario
        
    def trabajar(self):
        print(f"{self.nombre} esta realizando un trabajo de la empresa ")
class Gerente(Empleado):
    def __init__(self, nombre, salario, departamento):
        super().__init__(nombre, salario)
        self.departamento = departamento 
    def mostrar_info(self):
        print(f"Nombre: Atributo del padre: {self.nombre}")
        print(f"Salario: Atributo del padre: {self.salario}")
        print(f"Departamento: Atributo del hijo {self.departamento}")

def main():
    Gerente1 = Gerente("Carlos", 123000, "Sofware")
    Gerente1.mostrar_info()
 
if __name__== "__main__":
    main()
    
    
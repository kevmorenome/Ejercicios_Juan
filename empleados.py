from abc import ABC, abstractmethod

class Empleado(ABC):
    def __init__(self, nombre: str) -> None:
        self._nombre = None
        self.nombre = nombre
        
#Creamos los getter

    @property
    def nombre (self) -> str:
    #Tendrá un acceso seguro al nombre del empleado
        return self._nombre

    @nombre.setter
#Setter profesional con validación básica
    def nombre(self, valor: str) -> None:
    
        if isinstance (valor, str) and valor.strip ():
            self._nombre = valor.strip()
        else: 
            raise ValueError ("El nombre debe ser tipo texto.")
    
    @abstractmethod
    def trabajar (self) -> None:
    #Este metodo es oblagatrio en todas las clases hijas
        print(f"{self.nombre} esta escribiendo codigo en PYTHON")
class Gerente (Empleado):
    def trabajar (self) -> None:
        print(f"{self.nombre} esta administrando la empresa")

class Desarrollador(Empleado):
    def trabajar(self) -> None:
        print(f"{self.nombre} esta escribiendo código en PYTHON")


def ejecutar_tarea(empleado: Empleado):
    empleado.trabajar()
    
def main():
        gerente1 = Gerente("Sebastian Herradura")
        desarrollador1 = Desarrollador("Cristian Valero")
        print ("******POLIFORMISMO CON GETTER*****")
        ejecutar_tarea(gerente1)
        ejecutar_tarea(desarrollador1)
        print("\n*****POLIMORFISMO CON SETTER*****")
        desarrollador1.nombre = "Ñaño Riñones"
        gerente1.nombre = "Alberto PLazas"

if __name__ == "__main__":
        main()
    
class Automovil:
    def __init__(self, marca, modelo, color): #Constructor
        self.marca = marca
        self.modelo = modelo
        self.color = color
    def mostrar_info(self):
        print(f"La marca del vehiculo: {self.marca}")
        print(f"El modelo del vehiculo: {self.modelo}")
        print(f"El color de del vehiculo: {self.color}")
def main():
    marca = input(f"Ingrese la marca del vehiculo: ")
    modelo = input (f"Ingrese el modelo del vehiculo: ")
    color = input (f"Ingrese el color del vehiculo: ")
    vehiculo1 = Automovil(marca, modelo, color)
    vehiculo2 = Automovil("Camaron", 2027, "rojo")
    vehiculo1.mostrar_info()
    vehiculo2.mostrar_info()
if __name__ == "__main__":
    main()
 

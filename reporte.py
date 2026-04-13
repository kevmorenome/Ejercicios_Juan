"""from abc import ABC, abstractmethod
class Figura(ABC):
    @abstractmethod
    def calcular_area(self): #Metodo obligatorio para todlas las subclases
        pass
class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio
    def calcular_area(self):
        return 3.1416* (self.radio ** 2)
class Cuadrado(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def calcular_area(self):
        return (self.base * self.altura)
#Crearemos una funcion que utilizara polimorfismo
def mostrar_area (figura: Figura):
    print(f"Area: {figura.calcular_area():,.2f}")
def main():
    circulo = Circulo(5) #Creacion del objeto
    mostrar_area(circulo)
    cuadrado = Cuadrado(5, 10)
    mostrar_area(cuadrado)
if __name__ =="__main__":
    main()"""
from abc import ABC, abstractmethod
class GenerarReporte(ABC):
    @abstractmethod
    def generar_reporte(self) -> None:
        pass
#Fin de la clase padre el metodo se repetira en todas las clases
class SistemaPago(ABC):
    def __init__(self, monto: float) -> None:
        self.monto = monto
    @abstractmethod
    def procesar_pago(self) -> None:
        pass
class PagoBancario(SistemaPago, GenerarReporte):
    def procesar_pago(self) -> None:
        print(f"Procesando transferencia bancaria por {self.monto:,.2f}")
    def generar_reporte(self) -> None:
        print(f"Reporte de pago bancario por {self.monto:,.2f}")
class PagoCriptomoneda(SistemaPago):
    def procesar_pago(self) -> None:
        print(f"Procesando pago con Criptomoneda por {self.monto:,.2f}")
def ejecutar_pago(pago: SistemaPago) -> None:
    pago.procesar_pago()
def main():
    pago1 = PagoBancario(500000)
    pago2 = PagoCriptomoneda(760000)
    ejecutar_pago(pago1)
    pago1.generar_reporte()
    
if __name__ == "__main__":
    main()
       
from abc import ABC, abstractmethod
class GenerarReporte(ABC):
    @abstractmethod
    def generar_reporte(self) -> None:
        pass
class Sistemadepago(ABC):
    def __init__(self, monto: float) -> None:
        self.monto = monto
    @abstractmethod
    def procesar_pago(self) -> None:
        pass

class PagoBancario(Sistemadepago, GenerarReporte):
    def generar_reporte(self) -> None:
        print(f"PROCESANDO TRANSFERENCIA BANCARIA POR $ {self.monto:,.2f} ")
    def procesar_pago(self) -> None:
        print("Reporte de pago realizado mediante sistema bancario")
class Pago_Cripto(Sistemadepago):
    def generar_reporte(self) -> None:
        print(f"PROCESANDO TRANSFERENCIA BANCARIA POR $ {self.monto:,.2f} ")
    def procesar_pago(self) -> None:
        print(f"Procesando pago cripto moneda por $ {self.monto:,.2f} ")
def ejecutar_pago(pago: Sistemadepago) -> None:
    pago.procesar_pago()
def main() -> None:
    print("************ SISTEMA DE PAGOS *************")
    pago1 = PagoBancario(500000)
    pago2 = Pago_Cripto(75000)
    pago1.generar_reporte()
    ejecutar_pago(pago1)
    pago2.generar_reporte()
    ejecutar_pago(pago2)

if __name__ == "__main__":
    main()
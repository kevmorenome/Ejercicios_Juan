from abc import ABC, abstractmethod

# INTERFAZ (Movible)
class Movible(ABC):
    @abstractmethod
    def mover(self) -> None:
        pass



# CLASE ABSTRACTA VENDEDOR
class Vendedor(ABC):
    def __init__(self, nombre: str, apellido: str) -> None:
        self.__nombre = ""
        self.__apellido = ""
        self.nombre = nombre
        self.apellido = apellido

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if isinstance(valor, str) and valor.strip():
            self.__nombre = valor.strip().title()
        else:
            raise ValueError("Nombre inválido")

    @property
    def apellido(self) -> str:
        return self.__apellido

    @apellido.setter
    def apellido(self, valor: str) -> None:
        if isinstance(valor, str) and valor.strip():
            self.__apellido = valor.strip().title()
        else:
            raise ValueError("Apellido inválido")

    @abstractmethod
    def vender(self) -> None:
        pass


# VENDEDORES ESPECÍFICOS
class VendedorTienda(Vendedor):
    def vender(self) -> None:
        print(f"{self.nombre} {self.apellido} vende en una tienda física")


class VendedorOnline(Vendedor):
    def vender(self) -> None:
        print(f"{self.nombre} {self.apellido} vende por internet")


class VendedorPorMayor(Vendedor):
    def vender(self) -> None:
        print(f"{self.nombre} {self.apellido} vende al por mayor")


# SUBCLASES
class VendedorDomicilio(Vendedor, Movible):
    def vender(self) -> None:
        print(f"{self.nombre} {self.apellido} vende a domicilio")

    def mover(self) -> None:
        print(f"{self.nombre} se desplaza por la ciudad entregando pedidos")


class VendedorTelemercaderista(Vendedor):
    def vender(self) -> None:
        print(f"{self.nombre} {self.apellido} vende por llamadas telefónicas")


# DOS MÁS
class VendedorFreelance(Vendedor, Movible):
    def vender(self) -> None:
        print(f"{self.nombre} {self.apellido} vende de forma independiente")

    def mover(self) -> None:
        print(f"{self.nombre} se mueve entre clientes buscando ventas")


class VendedorExportador(Vendedor):
    def vender(self) -> None:
        print(f"{self.nombre} {self.apellido} vende productos al extranjero")


# FUNCIONES POLIMÓRFICAS
def vender(vendedor: Vendedor) -> None:
    vendedor.vender()


def mover(vendedor: Movible) -> None:
    vendedor.mover()


# MAIN
def main():
    try:
        vendedores = [
            VendedorTienda("Ana", "Lopez"),
            VendedorOnline("Carlos", "Perez"),
            VendedorPorMayor("Luis", "Gomez"),
            VendedorDomicilio("Maria", "Torres"),
            VendedorTelemercaderista("Sofia", "Ramirez"),
            VendedorFreelance("Pedro", "Diaz"),
            VendedorExportador("Laura", "Castro")
        ]

        print("=== SISTEMA DE VENDEDORES ===\n")

        print("=== VENTAS ===")
        for v in vendedores:
            vender(v)

        print("\n=== MOVIMIENTO ===")
        for v in vendedores:
            if isinstance(v, Movible):
                mover(v)

        print("\n=== ACTUALIZACIÓN DE DATOS ===")
        vendedores[0].nombre = "Camila"
        print(f"Nuevo nombre: {vendedores[0].nombre} {vendedores[0].apellido}")

        print("\n=== DATOS ACTUALIZADOS ===")
        for v in vendedores:
            vender(v)

    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
    
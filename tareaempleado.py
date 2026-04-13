from abc import ABC, abstractmethod

class Empleado(ABC):
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre  # usa el setter

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if isinstance(valor, str) and valor.strip():
            self._nombre = valor.strip()
        else:
            raise ValueError("El nombre debe ser un texto válido")

    @abstractmethod
    def trabajar(self) -> None:
        pass


# CLASES QUE YA TENÍA
class Gerente(Empleado):
    def trabajar(self) -> None:
        print(f"{self.nombre} está realizando la administración de la empresa")


class Desarrollador(Empleado):
    def trabajar(self) -> None:
        print(f"{self.nombre} está programando una solución en Python")

#NUEVAS CLASES
class Vendedor(Empleado):
    def trabajar(self) -> None:
        print(f"{self.nombre} está vendiendo productos")


class Tecnico(Empleado):
    def trabajar(self) -> None:
        print(f"{self.nombre} está reparando equipos")


class Secretario(Empleado):
    def trabajar(self) -> None:
        print(f"{self.nombre} está organizando documentos")


# POLIMORFISMO
def ejecutar_tarea(empleado: Empleado) -> None:
    empleado.trabajar()


def main():
    print("****** INICIO DEL PROGRAMA DE EMPLEADOS EMPRESA SENA *****\n")

    # CREAR EMPLEADOS
    desarrollador1 = Desarrollador("Alexander Joaquin")
    gerente1 = Gerente("Pedrito Perez")
    vendedor1 = Vendedor("Maria Gomez")
    tecnico1 = Tecnico("Carlos Ruiz")
    secretario1 = Secretario("Ana Torres")

    print("*** DATOS ORIGINALES ***")
    ejecutar_tarea(desarrollador1)
    ejecutar_tarea(gerente1)
    ejecutar_tarea(vendedor1)
    ejecutar_tarea(tecnico1)
    ejecutar_tarea(secretario1)

    # CAMBIAR NOMBRES
    print("\n*** CAMBIANDO NOMBRES ***")
    desarrollador1.nombre = "Vanessa Etoco"
    gerente1.nombre = "Luis Martinez"
    vendedor1.nombre = "Laura Diaz"
    tecnico1.nombre = "Andres Castro"
    secretario1.nombre = "Camila Rojas"

    print("\n*** DATOS ACTUALIZADOS ***")
    ejecutar_tarea(desarrollador1)
    ejecutar_tarea(gerente1)
    ejecutar_tarea(vendedor1)
    ejecutar_tarea(tecnico1)
    ejecutar_tarea(secretario1)


if __name__ == "__main__":
    main()
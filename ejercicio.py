class Empleado:
    def __init__(self, nombre, salario):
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

class Vendedor(Empleado):
    def __init__(self, nombre, salario, ciudad, comision):
        super().__init__(nombre, salario)
        self.ciudad = ciudad
        self.comision = comision
    def mostrar_info(self):
        print(f"Nombre del vendedor: Atributo del padre: {self.nombre}")
        print(f"Salario: Atributo del padre: {self.salario}")
        print(f"Ciudad es: {self.ciudad}")
        print(f"Comision es: {self.comision}")
def main():
    Gerente1 = Gerente("Carlos", 123000, "Sofware")
    Gerente1.mostrar_info()
    Vendedor1 = Vendedor("Dayvid", 50000, "Venezuela", 100000)
    Vendedor1.mostrar_info()


if __name__ == "__main__":
    main()
    
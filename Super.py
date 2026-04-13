"""class Padre:
    def __init__(self, mensaje):
        self.mensaje = mensaje

class Hijo(Padre):
    def __init__(self, mensaje, nombre):
        super().__init__(mensaje) #Reutiliza el constructor del padre
        self.nombre = nombre

def main():
    obj = Hijo("Hola desde la clase padre", "Luis") #Instancia
    print(f"{obj.mensaje}, {obj.nombre} \n")
    print(obj.mensaje)
    print(obj.nombre)

if __name__ == "__main__":
    main()"""

class Empleado:
    def ___init__(self, nombre, salario):
        self.nombre = nombre
        self.salario = salario
class Gerente (Empleado):
    def __init__(self, nombre, salario, departamento):
        super().__init__(nombre, salario) #Heredamos
        self.departamento = departamento
    def mostrar_info(self):
        print(f"Nombre: {self.nombre}, salario ${self.salario:,.0f} ")
        print(f"Departamento {self.departamento}")
def main():
    gerentes1 = Gerente("Luis", 24333234, "Innovacion")
    gerentes1.mostrar_info()
if __name__ == " __main__":
    main()


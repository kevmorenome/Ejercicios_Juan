class Empleado:
    def __init__(self, nombre: str):
        #validaremos el nombre utilizando metodos estaticos
        if not Empleado.validar_nombre(nombre):
            raise ValueError("El nombre debe ser un texto valido")
        self.nombre = nombre #Atributo publico
    def trabajar(self) -> None:
        print(f"{self.nombre} esta realizando tareas generales")
    @staticmethod
    def validar_nombre(nombre: str) -> bool:
        return isinstance(nombre, str)and nombre.strip() !=""
class Desarrollador(Empleado):
    def trabajar(self) -> None:
        print(f"{self.nombre} esta escribiendo codigo en Python y resolviendo problemas de codigo")
class Gerente(Empleado):
    def trabajar(self) -> None:
        print(f"{self.nombre} esta coordinando el equipo y gestionando proyoectos")
def ejecutar_tarea(empleado: Empleado) -> None:
    empleado.trabajar()
def main() -> None:
    print("\n valido 'Eduardo' ? ->", Empleado.validar_nombre('Eduardo'))
    print("¿Es valido ' ' ? ->", Empleado.validar_nombre(''))
    gerente1 = Gerente("Sofia")
    desarrollador = Desarrollador("Jose")
    ejecutar_tarea(gerente1)
    ejecutar_tarea(desarrollador)

if __name__ == "__main__":
    main()

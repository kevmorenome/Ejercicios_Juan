"""class Operacion():
    def __init__(self, numero1, numero2):
        self.numero1 = numero1
        self.numero2 = numero2
    def Calculadora(self):
        print("Vamos a iniciar operacion atentos")  
class Suma(Operacion):
    def __init__(self, numero1, numero2):
        super().__init__(numero1, numero2)
        print("Preparando la operacion suma")
        
    def Calculadora(self):
        super().Calculadora()
        resultado = self.numero1 + self.numero2
        print(f"El resultado de la suma es: {resultado}")
class Resta(Operacion):
        def __init__(self, numero1, numero2):
            super().__init__(numero1, numero2)
            print("Preparando la operacion de resta")
        def Calculadora(self):
           
            resultado = self.numero1 - self.numero2
            print(f"El resultado de la Resta es: {resultado}") 
            
class Multiplicacion(Operacion):
        def __init__(self, numero1, numero2):
            super().__init__(numero1, numero2)
            print("Preparando la operacion de multiplicacion")
        def Calculadora(self):
            resultado1 = self.numero1 * self.numero2
            print(f"El resultado de la Multiplicacion es: {resultado1}")
        
class Division(Operacion):
        def __init__(self, numero1, numero2):
            super().__init__(numero1, numero2)
            print("Preparando la operacion de Division")
        def Calculadora(self):
            resultado = self.numero1 / self.numero2
            print(f"El resultado de la Division es: {resultado}")
class Potenciacion(Operacion):
        def __init__(self, numero1, numero2):
            super().__init__(numero1, numero2)
            print("Preparando la operacion de Potencia")
        def Calculadora(self):
            resultado = self.numero1 ** self.numero2
            print(f"El resultado de la Potenciacion es: {resultado}")
            
def main():
    operacion1 = Suma(20,30)
    operacion1.Calculadora ()
    operacion2 = Resta(50,30)
    operacion2.Calculadora()
    operacion3 = Multiplicacion(2,2)
    operacion3.Calculadora()
    operacion4 = Division(2,10)
    operacion4.Calculadora()
    operacion5 = Potenciacion(4,4)
    operacion5.Calculadora()
    
if __name__ == "__main__":
    main()"""
    
class Operacion:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def validar(self): 
        if not isinstance(self.a, (int,float)) or not isinstance(self.b, (int,float)):
            raise ValueError("Los valores deben ser numericos")
    def mostrar_datos(self):
        print(f"Los datos proporcionados son: {self.a} y {self.b}")
        
    def calcular(self):
        print("Realizando la creacion matematica")
        
class Resta(Operacion):
    def calcular(self):
        super().validar()
        super().mostrar_datos()
        super().calcular()
        resultado = self.a - self.b
        print(f"resultado de la suma es: {resultado}")
class Division(Operacion):
    def calcular(self):
        super().validar()
        super().mostrar_datos()
        super().calcular()
        if self.b and self.a == 0:
            print("No se puede dividir en cero")
        else:
            resultado = self.a / self.b
            print(f"resultado de la division es: {resultado}")
class Suma(Operacion):
    def calcular(self):
        super().validar()
        super().mostrar_datos()
        super().calcular()
        resultado = self.a + self.b
        print(f"resultado de la suma es: {resultado}")
class Potenciacion(Operacion):
    def calcular(self):
        super().validar()
        super().mostrar_datos()
        super().calcular()
        if self.b > 3:
            print("El segundo numero no puede ser mayor a 3")
        else:
            resultado = self.a ** self.b
            print(f"resultado de la suma es: {resultado}")
        
def main():
    print()
    
    numero1 = int(input("Ingrese el primer numero"))
    numero2 = int(input("Ingrese el segundo numero"))
    operacion1 = Suma(numero1,numero2)
    operacion1.calcular()
    operacion2 = Division(numero1,numero2)
    operacion2.calcular()
    operacion3 = Resta(numero1,numero2)
    operacion3.calcular()
    operacion4 = Potenciacion(numero1,numero2)
    operacion4.calcular()
    
if __name__ == "__main__":
        main()
        
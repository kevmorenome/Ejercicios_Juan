def mostrar_inventario(productos):
    print("***INVENTARIO ACTUAL***")
    if not productos:
        print("No hay productos registrados")
        return
    for i, producto in enumerate(productos,start=1):
        print(f"{i}.{producto['nombre']} - ${producto['precio']:.2f}") 
    
def main():
    inventario = [
        {"nombre": "Taladro", "precio":150000 },
        {"nombre": "Martillo", "precio": 40000},
        {"nombre": "Destornillador", "precio": 25000}
    ]
    mostrar_inventario(inventario)
if __name__ == "__main__":
    main()
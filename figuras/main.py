import figuras

def validar_numero_positivo(mensaje: str) -> float:
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0:
                return valor
            else:
                print("Error: El valor debe ser positivo")
        except ValueError:
            print("Error: Debe ingresar un número válido")

def main():
    print("=" * 60)
    print("CALCULADORA DE ÁREAS DE FIGURAS GEOMÉTRICAS")
    print("=" * 60)

    print("\n--- CUADRADO ---")
    lado = validar_numero_positivo("Ingrese el lado del cuadrado: ")
    area_cuad = figuras.area_cuadrado(lado)
    print(f"El área del cuadrado es: {area_cuad:.2f}")

    print("\n--- CÍRCULO ---")
    radio = validar_numero_positivo("Ingrese el radio del círculo: ")
    area_circ = figuras.area_circulo(radio)
    print(f"El área del círculo es: {area_circ:.2f}")

    print("\n--- TRIÁNGULO ---")
    base_tri = validar_numero_positivo("Ingrese la base del triángulo: ")
    altura_tri = validar_numero_positivo("Ingrese la altura del triángulo: ")
    area_tri = figuras.area_triangulo(base_tri, altura_tri)
    print(f"El área del triángulo es: {area_tri:.2f}")

    print("\n--- RECTÁNGULO ---")
    base_rec = validar_numero_positivo("Ingrese la base del rectángulo: ")
    altura_rec = validar_numero_positivo("Ingrese la altura del rectángulo: ")
    area_rec = figuras.area_rectangulo(base_rec, altura_rec)
    print(f"El área del rectángulo es: {area_rec:.2f}")

    print("\n" + "=" * 60)
    print("RESUMEN DE ÁREAS CALCULADAS")
    print("=" * 60)
    print(f"Cuadrado: {area_cuad:.2f}")
    print(f"Círculo: {area_circ:.2f}")
    print(f"Triángulo: {area_tri:.2f}")
    print(f"Rectángulo: {area_rec:.2f}")
    print("=" * 60)

if __name__ == "__main__":
    main()

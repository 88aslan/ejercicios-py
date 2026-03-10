import math

class Poste:
    def __init__(self, altura: float, angulo_suelo: float, precio_metro: float) -> None:
        self.altura: float = altura
        self.angulo_suelo: float = angulo_suelo
        self.precio_metro: float = precio_metro

    def calcular_longitud_cable(self) -> float:
        angulo_rad: float = math.radians(self.angulo_suelo)
        return self.altura / math.sin(angulo_rad)

    def calcular_precio_total(self) -> float:
        return self.calcular_longitud_cable() * self.precio_metro

    def calcular_angulo_con_poste(self) -> float:
        return 90.0 - self.angulo_suelo

    def mostrar_informacion(self) -> None:
        longitud: float = self.calcular_longitud_cable()
        precio: float = self.calcular_precio_total()
        angulo_poste: float = self.calcular_angulo_con_poste()

        print(f"Altura del poste: {self.altura} metros")
        print(f"Ángulo con el suelo: {self.angulo_suelo}°")
        print(f"Longitud del cable necesaria: {longitud:.2f} metros")
        print(f"Precio por metro: ${self.precio_metro:,.0f}")
        print(f"Precio total del cable: ${precio:,.2f}")
        print(f"Ángulo del cable con el poste: {angulo_poste}°")

class ComparadorPostes:
    def __init__(self, poste1: Poste, poste2: Poste) -> None:
        self.poste1: Poste = poste1
        self.poste2: Poste = poste2

    def comparar_cable(self) -> str:
        long1: float = self.poste1.calcular_longitud_cable()
        long2: float = self.poste2.calcular_longitud_cable()

        if long1 > long2:
            return f"El Poste 1 requiere más cable ({long1:.2f} m > {long2:.2f} m)"
        elif long2 > long1:
            return f"El Poste 2 requiere más cable ({long2:.2f} m > {long1:.2f} m)"
        else:
            return "Ambos postes requieren la misma longitud de cable"

def main() -> None:
    print("=" * 60)
    print("CÁLCULO DE CABLES PARA POSTES")
    print("=" * 60)

    poste1: Poste = Poste(20.0, 30.0, 12000.0)
    poste2: Poste = Poste(30.0, 45.0, 18000.0)

    print("\n--- POSTE 1 ---")
    poste1.mostrar_informacion()

    print("\n--- POSTE 2 ---")
    poste2.mostrar_informacion()

    comparador: ComparadorPostes = ComparadorPostes(poste1, poste2)
    print("\n--- COMPARACIÓN ---")
    print(comparador.comparar_cable())

    print("=" * 60)

if __name__ == "__main__":
    main()

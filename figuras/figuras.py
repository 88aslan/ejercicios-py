import math

def area_cuadrado(lado: float) -> float:
    return lado * lado

def area_circulo(radio: float) -> float:
    return math.pi * radio * radio

def area_triangulo(base: float, altura: float) -> float:
    return (base * altura) / 2

def area_rectangulo(base: float, altura: float) -> float:
    return base * altura


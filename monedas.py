def validar_moneda(valor):
    denominaciones_validas = [50, 100, 200, 500, 1000]
    return valor in denominaciones_validas

def procesar_monedas():
    print("=" * 60)
    print("EJERCICIO DE MONEDAS")
    print("=" * 60)
    print("Denominaciones válidas: $50, $100, $200, $500, $1000")
    print("-" * 60)

    total = 0
    monedas_500 = 0
    monedas_1000 = 0
    intentos_invalidos = 0
    monedas_procesadas = 0

    while monedas_procesadas < 10:
        try:
            valor = float(input(f"Ingrese el valor de la moneda {monedas_procesadas + 1}: $"))

            if validar_moneda(valor):
                total += valor
                if valor == 500:
                    monedas_500 += 1
                elif valor == 1000:
                    monedas_1000 += 1
                monedas_procesadas += 1
                print(f"✓ Moneda válida: ${valor:,.0f}")
            else:
                intentos_invalidos += 1
                print(f"✗ Moneda no válida: ${valor:,.0f}")
                print("  Denominaciones válidas: $50, $100, $200, $500, $1000")

        except ValueError:
            intentos_invalidos += 1
            print("✗ Error: Debe ingresar un número válido")

    print("\n" + "=" * 60)
    print("RESULTADOS")
    print("=" * 60)
    print(f"a. Valor total en monedas: ${total:,.2f}")
    print(f"b. Monedas de $500: {monedas_500}")
    print(f"   Monedas de $1000: {monedas_1000}")
    print(f"c. Intentos de monedas no válidas: {intentos_invalidos}")
    print("=" * 60)

    return {
        'total': total,
        'monedas_500': monedas_500,
        'monedas_1000': monedas_1000,
        'invalidos': intentos_invalidos
    }

if __name__ == "__main__":
    resultados = procesar_monedas()
    print ("\n" + "=" * 60)
    print("RESUMEN FINAL")
    print("=" * 60)
    print(f"Total acumulado: ${resultados['total']:,.2f}")
    print(f"Monedas de $500: {resultados['monedas_500']}")
    print(f"Monedas de $1000: {resultados['monedas_1000']}")
    print(f"Intentos de monedas no válidas: {resultados['invalidos']}")
    print("=" * 60)


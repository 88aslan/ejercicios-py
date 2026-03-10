

class Funcionalidad:
    id: str
    valor_base: float
    esta_devuelta: bool
    self.bugs: list[Bug]

    def __init__(self, id: str, valor_base: float = 10.0):
        self.id = id
        self.valor_base = valor_base
        self.esta_devuelta = False
        self.bugs = []

class Bug:
    id: str
    complejidad: str
    def __init__(self, id: str, complejidad: str):
        self.id = id
        self.complejidad = complejidad

class Ingeniero:
    nombre: str
    funcionalidades_hechas: list[Funcionalidad]
    funcionalidades_devueltas: list[Funcionalidad]

    def __init__(self, nombre: str):
        self.nombre = nombre
        self.funcionalidades_hechas = []
        self.funcionalidades_devueltas = []

    def agregar_funcionalidad(self, funcionalidad: Funcionalidad) -> None:
        self.funcionalidades_hechas.append(funcionalidad)

    def marcar_devuelta(self, id_funcionalidad: str) -> bool:
        for func in self.funcionalidades_hechas:
            if func.id == id_funcionalidad and not func.esta_devuelta:
                func.esta_devuelta = True
                self.funcionalidades_devueltas.append(func)
                return True
        return False

    def agregar_bug(self, id_funcionalidad: str, id_bug: str, complejidad: str) -> bool:
        for func in self.funcionalidades_hechas:
            if func.id == id_funcionalidad:
                func.bugs.append(Bug(id_bug, complejidad))
                return True
        return False

    # bajo requerimiento
    def calcular_salario(self) -> float:
        total_funcionalidades = len(self.funcionalidades_hechas)
        total_devueltas = len(self.funcionalidades_devueltas)

        valor_bruto = total_funcionalidades * 10.0

        if total_devueltas < 3:
            penalizacion_devueltas = total_devueltas * 2.0
        elif total_devueltas <= 6:
            penalizacion_devueltas = total_devueltas * 3.0
        else:
            penalizacion_devueltas = total_devueltas * 4.0

        penalizacion_bugs = 0.0
        for func in self.funcionalidades_hechas:
            for bug in func.bugs:
                if bug.complejidad == "A":
                    penalizacion_bugs += 1.0
                elif bug.complejidad == "B":
                    penalizacion_bugs += 3.0
                elif bug.complejidad == "C":
                    penalizacion_bugs += 5.0

        return valor_bruto - penalizacion_devueltas - penalizacion_bugs

    def mostrar_resumen(self) -> str:
        return f"{self.nombre}: ${self.calcular_salario():.2f}"

class SistemaGestion:
    ingenieros: dict[str, Ingeniero]
    funcionalidades: dict[str, Funcionalidad]
    contador_func: int
    contagor_bugs: int

    def __init__(self):
        self.ingenieros = {}
        self.funcionalidades = {}
        self.contador_func = 0
        self.contador_bugs = 0

    def crear_ingeniero(self, nombre: str) -> None:
        if nombre not in self.ingenieros:
            self.ingenieros[nombre] = Ingeniero(nombre)

    def crear_funcionalidad(self) -> str:
        self.contador_func += 1
        id_func = f"FUNC-{self.contador_func:03d}"
        func = Funcionalidad(id_func)
        self.funcionalidades[id_func] = func
        return id_func

    def mostrar_menu(self) -> None:
        print("\n" + "="*50)
        print("SISTEMA DE GESTIÓN DE INGENIEROS")
        print("="*50)
        print("1. Crear ingeniero")
        print("2. Asignar funcionalidad a ingeniero")
        print("3. Marcar funcionalidad como devuelta")
        print("4. Reportar bug en funcionalidad")
        print("5. Calcular salarios")
        print("6. Salir")
        print("-"*50)

    def ejecutar(self) -> None:
        while True:
            self.mostrar_menu()
            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                nombre = input("Nombre del ingeniero: ")
                self.crear_ingeniero(nombre)
                print(f"Ingeniero {nombre} creado")

            elif opcion == "2":
                if not self.ingenieros:
                    print("Primero debe crear un ingeniero")
                    continue

                print("Ingenieros disponibles:")
                for ing in self.ingenieros:
                    print(f"- {ing}")

                nombre = input("Nombre del ingeniero: ")
                if nombre not in self.ingenieros:
                    print("Ingeniero no existe")
                    continue

                id_func = self.crear_funcionalidad()
                self.ingenieros[nombre].agregar_funcionalidad(self.funcionalidades[id_func])
                print(f"Funcionalidad {id_func} asignada a {nombre}")

            elif opcion == "3":
                id_func = input("ID de la funcionalidad: ")
                if id_func not in self.funcionalidades:
                    print("Funcionalidad no existe")
                    continue

                for ing in self.ingenieros.values():
                    if ing.marcar_devuelta(id_func):
                        print(f"Funcionalidad {id_func} marcada como devuelta")
                        break
                else:
                    print("Funcionalidad no encontrada en ningún ingeniero")

            elif opcion == "4":
                id_func = input("ID de la funcionalidad: ")
                if id_func not in self.funcionalidades:
                    print("Funcionalidad no existe")
                    continue

                print("Complejidades: A (10%), B (30%), C (50%)")
                complejidad = input("Complejidad del bug (A/B/C): ").upper()
                if complejidad not in ["A", "B", "C"]:
                    print("Complejidad inválida")
                    continue

                self.contador_bugs += 1
                id_bug = f"BUG-{self.contador_bugs:03d}"

                for ing in self.ingenieros.values():
                    if ing.agregar_bug(id_func, id_bug, complejidad):
                        print(f"Bug {id_bug} reportado en {id_func}")
                        break
                else:
                    print("Funcionalidad no encontrada")

            elif opcion == "5":
                if not self.ingenieros:
                    print("No hay ingenieros registrados")
                    continue

                print("\n" + "="*50)
                print("RESULTADOS MENSUALES")
                print("="*50)

                salarios = []
                for ing in self.ingenieros.values():
                    salario = ing.calcular_salario()
                    salarios.append((ing.nombre, salario))
                    print(f"{ing.nombre}: ${salario:.2f}")

                if len(salarios) >= 2:
                    mayor = max(salarios, key=lambda x: x[1])
                    print("-"*50)
                    print(f"El ingeniero que más ganó fue {mayor[0]} con ${mayor[1]:.2f}")
                print("="*50)

            elif opcion == "6":
                print("Saliendo del sistema...")
                break

            else:
                print("Opción inválida")

if __name__ == "__main__":
    sistema = SistemaGestion()
    sistema.ejecutar()

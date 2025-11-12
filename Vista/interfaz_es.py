class InterfazES:
    @staticmethod
    def mostrar(texto: str) -> None:
        print(texto)

    @staticmethod
    def leer_texto(prompt: str) -> str:
        return input(prompt).strip()

    @staticmethod
    def leer_float(prompt: str) -> float:
        while True:
            valor = input(prompt).strip()
            try:
                return float(valor)
            except ValueError:
                print("Entrada no válida. Introduce un número válido.")

    @staticmethod
    def leer_bool(prompt: str) -> bool:
        while True:
            valor = input(prompt + " (s/n): ").strip().lower()
            if valor in ("s","si","y","yes","true","t"):
                return True
            if valor in ("n","no","false","f"):
                return False
            print("Respuesta no válida.")

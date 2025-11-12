 class Vivienda:
    def __init__(self, direccion: str, m2: float):
        self._direccion = direccion
        self._m2 = float(m2)

    def get_direccion(self) -> str:
        return self._direccion

    def get_m2(self) -> float:
        return self._m2

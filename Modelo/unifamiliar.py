from Modelo.vivienda import Vivienda

class Unifamiliar(Vivienda):
    def __init__(self, direccion: str, m2: float, m2patio: float):
        super().__init__(direccion, m2)
        self._m2patio = float(m2patio)

    def get_m2patio(self) -> float:
        return self._m2patio

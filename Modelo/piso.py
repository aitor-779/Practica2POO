from Modelo.vivienda import Vivienda

class Piso(Vivienda):
    def __init__(self, direccion: str, m2: float, ascensor: bool):
        super().__init__(direccion, m2)
        self._ascensor = bool(ascensor)

    def get_ascensor(self) -> bool:
        return self._ascensor

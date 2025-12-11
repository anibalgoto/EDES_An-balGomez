from Vivienda import Vivienda

class Piso(Vivienda):
    def __init__(self, direccion, superficie, precio_alquiler,planta, numero_puerta, garaje=False, trastero=False):
        super().__init__(direccion, superficie, precio_alquiler)
        self.planta = planta
        self.numero_puerta = numero_puerta
        self.garaje = garaje
        self.trastero = trastero

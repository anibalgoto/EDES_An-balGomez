from Vivienda import Vivienda

class CasaUnifamiliar(Vivienda):
    def __init__(self, direccion, superficie, precio_alquiler,patio, jardin, adosada, aislada, plaza_aparcamiento):
        super().__init__(direccion, superficie, precio_alquiler)
        self.patio = patio
        self.jardin = jardin
        self.adosada = adosada
        self.aislada =aislada
        self.plaza_aparcamiento = plaza_aparcamiento

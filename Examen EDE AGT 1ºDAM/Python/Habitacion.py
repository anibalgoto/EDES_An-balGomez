class Habitacion:
    def __init__(self, tipo, superficie, ventana_exterior):
        self.tipo = tipo              
        self.superficie = superficie
        self.ventana_exterior = ventana_exterior

    def __str__(self):
        return f"{self.tipo} ({self.superficie} meetros cuadrados, {self.ventana_exterior})"
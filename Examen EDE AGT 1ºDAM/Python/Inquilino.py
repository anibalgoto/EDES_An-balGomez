class Inquilino:
    def __init__(self, nombre, dni, telefono):
        self.nombre = nombre
        self.dni = dni
        self.telefono = telefono
        self.vivienda_ocupada = None

    def ocupar_vivienda(self, vivienda):
        if self.vivienda_ocupada is not None:
            print("Este inquilino está ocupando una vivienda ya.")
            return

        if vivienda.estado == "OCUPADA":
            print("La vivienda ya está ocupada.")
            return

        vivienda.estado = "OCUPADA"
        vivienda.inquilino_actual = self
        self.vivienda_ocupada = vivienda

    def desocupar_vivienda(self):
        if self.vivienda_ocupada is None:
            print("Este inquilino no ocupa ninguna vivienda.")
            return

        vivienda = self.vivienda_ocupada
        vivienda.estado = "Disponible"
        vivienda.inquilino_actual = None
        self.vivienda_ocupada = None

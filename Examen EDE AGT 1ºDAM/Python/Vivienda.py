class Vivienda:
    def __init__(self, direccion, superficie, precio_alquiler):
        self.direccion = direccion
        self.superficie = superficie
        self.precio_alquiler = precio_alquiler
        self.estado = True  
        self.inquilino_actual = None
        self.habitaciones = []

    def añadir_inquilino(self, inquilino):
        if self.estado:
            self.inquilino_actual = inquilino
            self.estado = False
        else:
            print("La vivienda está ocupada.")

    def eliminar_inquilino(self):
        self.inquilino_actual = None
        self.estado = True

    def añadir_habitacion(self, habitacion):
        self.habitaciones.append(habitacion)

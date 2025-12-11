from Vivienda import Vivienda
from CasaUnifamiliar import CasaUnifamiliar
from Habitacion import Habitacion
from Inquilino import Inquilino
from Piso import Piso
from ComunidadVecinos import ComunidadVecinos

if __name__ == "__main__":
    
    Casaunifamiliar= CasaUnifamiliar(
        patio=True
        jardin=False 
        adosada=True
        aislada= False 
        plaza_aparcamiento=True
    )

    piso=Piso(
        planta="3"
        numero_puerta="32"
        garaje= True
        trastero= False
    )

    habitacion=Habitacion(
        tipo="Salón"
        superficie= "32m"
        ventana_exterior=True
    )
    inquilino=Inquilino(
        nombre="Anibal"
        dni="95285282G"
        telefono="1538532985"
    )
# Clase Celda
class Celda:
    def __init__(self, tipo=0):
        # Inicializar el tipo
        self.tipo = tipo  
        # Simbolo
        self.simbolo = {0:"⬛", 1:"🏢", 2:"🟦", 3:"🟢", 4:"🕳️ ", 5:"🔹"}[tipo]
        # Costo
        self.costo = {0:1,1:float('inf'),2:3,3:1,4:1,5:1}[tipo]

    # Cambiar tipo de celda
    def set_tipo(self, tipo):
        # Cambiar el tipo de la celda
        self.tipo = tipo
        # Actualizar símbolo y costo
        self.simbolo = {0:"⬛", 1:"🏢", 2:"🟦", 3:"🟢", 4:"🕳️ ", 5:"🔹"}[tipo]
        self.costo = {0:1,1:float('inf'),2:3,3:1,4:1,5:1}[tipo]

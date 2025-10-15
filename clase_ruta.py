
class Ruta:
    def __init__(self, nodos):
        # Lista de tuplas (fila, col)
        self.nodos = nodos  

    def marcar_en_mapa(self, matriz, tipo=5):
        # Omitir inicio y fin
        for f, c in self.nodos[1:-1]:
            matriz[f][c].set_tipo(tipo)

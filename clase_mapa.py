import random

# Importamos las clases
from clase_celda import Celda
from interfaz import InterfazUsuario 

# Clase Mapa
class Mapa (InterfazUsuario):
    # Inicializar
    def __init__(self, filas, columnas):
        # Inicializar filas y columnas
        self.filas = filas
        self.columnas = columnas

        # Inicializar matriz
        self.matriz = [[Celda(0) for _ in range(columnas)] for _ in range(filas)]

        # Inicializar inicio y fin
        self.inicio = None
        self.fin = None
 
    # Agregar obstaculo manual
    def obstaculo_manual(self):
        # Opciones
        print("--- Tipos de obstáculos ---")
        print("1. 🏢 Edificio")
        print("2. 🟦 Agua")
        print("3. ⬛ Camino Libre")
        print("0. Cancelar")

        # Pedir opcion
        opcion = self.pedir_opcion([0,1,2,3])
        if opcion == 0: return 
        
        # Pedir celda
        f, c = self.pedir_celda(self,"del obstáculo")
        if (f, c) in [self.inicio, self.fin]:
            print("⚠️ No puedes poner un obstáculo en inicio o fin.")
            return
        if opcion == 1: self.matriz[f][c].set_tipo(1)
        elif opcion == 2: self.matriz[f][c].set_tipo(2)
        elif opcion == 3: self.matriz[f][c].set_tipo(0)

    # Generar obstaculos aleatorios
    def obstaculos_aleatorios(self):
        # Reiniciar toda la matriz a vacía
        for i in range(self.filas):
            for j in range(self.columnas):
                self.matriz[i][j].set_tipo(0)  # Camino libre

        # Mantener inicio y fin
        if self.inicio:
            f, c = self.inicio
            self.matriz[f][c].set_tipo(3)

        if self.fin:
            f, c = self.fin
            self.matriz[f][c].set_tipo(4)

        # Generar obstaculos aleatoriamente
        for i in range(self.filas):
            for j in range(self.columnas):
                # No modificar inicio ni fin
                if (i, j) == self.inicio or (i, j) == self.fin:
                    continue

                r = random.random()
                if r < 0.2:
                    self.matriz[i][j].set_tipo(1)
                elif r < 0.4:
                    self.matriz[i][j].set_tipo(2)
        
    # Mostrar mapa
    def mostrar(self, temporal=None):
            # Si se pasa temporal, mostrarlo en lugar de matriz real
            if temporal:
                mostrar = temporal 
            else:
                mostrar = self.matriz

            # Imprimir matriz
            for fila in mostrar:
                for celda in fila:
                    print(celda.simbolo, end=" ")
                print()

    # Movimiento valido o no
    def mover(self, fila, col):
        # Verificar si se puede mover a esa celda
        if fila < 0 or fila >= self.filas or col < 0 or col >= self.columnas:
            return False
        return True
    
    # Obtener costo
    def get_costo(self, fila, col):
        return self.matriz[fila][col].costo

    # Copiar matriz
    def copiar_matriz(self):
        # Devolver copia de la matriz (solo tipo de cada celda)
        return [[Celda(celda.tipo) for celda in fila] for fila in self.matriz]

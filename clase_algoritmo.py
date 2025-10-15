# Para la cola de prioridad, al usar siempre saca el nodo con menor valor (f)
import heapq 


class AlgoritmoBusqueda:
    def buscar_ruta(self, mapa, inicio, fin):
        raise NotImplementedError

# Clase A*
class A_estrella (AlgoritmoBusqueda):
    # Distancia manhattan
    def manhattan(self, a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    
    # Movimientos posibles
    def vecinos(self, pos, mapa):
        fila, col = pos
        movimientos = [(-1,0),(1,0),(0,-1),(0,1)]

        # Recorrer en movimientos
        for f, c in movimientos:  
            nueva_f, nueva_c = fila + f, col + c

            # Validar que esté dentro del mapa
            if mapa.mover(nueva_f,nueva_c):
                yield (nueva_f, nueva_c)

    # Buscar ruta
    def buscar_ruta(self, mapa, inicio, fin):
        # Cola de prioridad, cada elemento es (f, nodo), f = costo total y nodo es la posicion
        abiertos = []

        # Insertar elementos a la cola respetando la prioridad
        heapq.heappush(abiertos, (self.manhattan(inicio,fin), inicio))

        # Diccionario para recordar el mejor camino
        de_donde = {inicio: None}

        # Costos acumulados g
        costo_g = {inicio: 0}

        while abiertos:
            # Elegir el nodo con menor f
            _, actual = heapq.heappop(abiertos)

            # Si llegamos al fin, reconstruir camino
            if actual == fin:
                # Lista vacia para guardar los nodos
                camino = []
                while actual:
                    # Agregar el nodo a la lista camino
                    camino.append(actual)

                    # Ver donde estaba antes
                    actual = de_donde[actual]
                
                # Revertir el camino para que sea desde inicio al fin
                camino.reverse()

                # Retornar el camino
                return camino

            # Revisar vecinos
            for vecino in self.vecinos(actual, mapa):
                # Ya que es una tupla, separamos fila y columna
                fila, col = vecino

                # Evitar obstáculos (1 = edificio, 2 = agua)
                if mapa.matriz[fila][col].tipo == 1:
                    continue

                # Calcular nuevo costo g
                nuevo_costo = costo_g[actual] + mapa.get_costo(fila, col)

                # Si el vecino no fue visitado o encontramos mejor costo
                if vecino not in costo_g or nuevo_costo < costo_g[vecino]:
                    # Actualizar costo real g (costo desde inicio hasta este nodo vecino)
                    costo_g[vecino] = nuevo_costo

                    # Calcular f que seria la prioridad
                    prioridad = nuevo_costo + self.manhattan(vecino, fin)  

                    # Insertar a la cola "abiertos" de acuerdo a la prioridad
                    heapq.heappush(abiertos, (prioridad, vecino))

                    # Guardamos su padre
                    de_donde[vecino] = actual
                
        # Si no hay camino
        return None

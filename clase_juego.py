import os

# Importar clases
from clase_mapa import Mapa
from clase_algoritmo import A_estrella
from clase_ruta import Ruta
from interfaz import InterfazUsuario  

# Limpiar la consola
def limpiar():
    os.system("cls" if os.name == "nt" else "clear")

# Clase Juego
class Juego (InterfazUsuario):
    # Inicializar
    def __init__(self):
        self.mapa = None

        # Instanciar un objeto de tipo a_estrella
        self.algoritmo = A_estrella()

        self.mostrar_camino = False
        self.matriz_temporal = None

    # Colocar inicio y fin
    def colocar_inicio_fin(self):
        # Si habia inicio cambiar a vacio
        if self.mapa.inicio:
            f, c = self.mapa.inicio
            self.mapa.matriz[f][c].set_tipo(0)

        # Pedir posicion del inicio
        print("Colocar inicio:")
        f, c = self.pedir_celda(self.mapa,"del inicio")
        self.mapa.matriz[f][c].set_tipo(3)
        self.mapa.inicio = (f, c)

        # Si habia fin cambiar a vacio
        if self.mapa.fin:
            f, c = self.mapa.fin
            self.mapa.matriz[f][c].set_tipo(0)

        print("Colocar fin:")
        while True:
            # Pedir posicion del fin
            f, c = self.pedir_celda(self.mapa,"del fin")

            # Si es igual al inicio
            if (f, c) == self.mapa.inicio:
                print("⚠️  No puedes colocar el fin en la misma posición que el inicio.")
            else:
                self.mapa.matriz[f][c].set_tipo(4)
                self.mapa.fin = (f, c)
                break

    # Encontrar ruta
    def encontrar_ruta(self):
        # Si no hay inicio y fin
        if not self.mapa.inicio or not self.mapa.fin:
            print("⚠️  Debes establecer inicio y fin primero.")
            return
        
        # Buscar ruta
        camino = self.algoritmo.buscar_ruta(self.mapa, self.mapa.inicio, self.mapa.fin)

        # Si existe camino
        if camino:
            self.matriz_temporal = self.mapa.copiar_matriz()
            # Crear objeto de tipo Ruta
            ruta = Ruta(camino)
            # Utilizar metodo para marcar
            ruta.marcar_en_mapa(self.matriz_temporal)
            print("Camino encontrado...")
            self.mapa.mostrar(self.matriz_temporal)
            self.mostrar_camino = True
            input("Enter para continuar...")
        else:
            print("❌ No hay ruta posible")
            input("Enter para continuar...")

    # Jugar
    def jugar(self):
        # bucle infinito para el juego
        while True:
            limpiar()
            # opciones
            print("=== CALCULADORA DE RUTAS ===")
            print("1. Jugar")
            print("0. Salir")
            opcion = self.pedir_opcion([1,0])

            # si decide no jugar
            if opcion == 0:
                print("Chau chau👋")
                break

            # --- Crear mapa ---
            limpiar()
            print("--- Creación de mapa ---")

            # pedir dimension del mapa
            filas = self.pedir_numero("Filas: ")
            columnas = self.pedir_numero("Columnas: ")

            self.mapa = Mapa(filas,columnas)
            limpiar()

            self.mostrar_camino=False
            self.matriz_temporal=None

            while True:
                limpiar()
                # Si ya se calculo el camino que muestre en consola
                if self.mostrar_camino and self.matriz_temporal:
                    self.mapa.mostrar(self.matriz_temporal)
                else:
                    self.mapa.mostrar()
                
                # opciones 
                print("1. Agregar inicio y fin")
                print("2. Agregar obstáculo manual")
                print("3. Agregar obstáculos aleatorios")
                print("4. Encontrar ruta")
                print("0. Volver")

                # Pedimos la opcion
                opcion = self.pedir_opcion([0,1,2,3,4])
                limpiar()

                # Opcion volver
                if opcion == 0:
                    break
                
                # Opcion colocar inicio y fin
                elif opcion == 1:
                    limpiar()
                    self.mapa.mostrar()
                    self.colocar_inicio_fin()
                    self.matriz_temporal = None

                # Opcion agregar obstaculo manual
                elif opcion == 2:
                    limpiar()
                    self.mapa.mostrar()
                    self.mapa.obstaculo_manual()
                    self.mostrar_camino = False      
                    self.matriz_temporal = None

                # Opcion agregar obstaculos aleatoriamente
                elif opcion == 3:
                    self.mostrar_camino = False
                    limpiar()
                    self.mapa.mostrar()
                    self.mapa.obstaculos_aleatorios()
                    self.matriz_temporal = None 

                # Opcion encontrar ruta
                elif opcion == 4:
                    if not self.mapa.inicio and not self.mapa.fin:
                        print("❌ No existe un inicio ni un fin...")
                        input("Enter para continuar...")
                        
                    self.mapa.mostrar(self.matriz_temporal)
                    self.encontrar_ruta()
                    

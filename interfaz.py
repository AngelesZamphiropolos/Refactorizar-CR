from abc import ABC

class InterfazUsuario(ABC):
    
    # Pedir numero
    def pedir_numero(self, mensaje=""):
        while True:
            # Si es entero
            try:
                return int(input(mensaje))
            # Si no es entero imprime esto
            except ValueError:
                print("⚠️  Ingresa un número entero.")

    # Pedir opcion
    def pedir_opcion(self, opciones, mensaje="Opción: "):
        while True:
            # Pedir numero
            op = self.pedir_numero(mensaje)
            # Verificar opcion
            if op in opciones:
                return op
            print(f"⚠️  Opción no válida. Debe ser {opciones}.")

    # Validar celda
    def validar_celda(self, matriz, fila, col):
        return 0 <= fila < matriz.filas and 0 <= col < matriz.columnas

    # Pedir posicion
    def pedir_celda(self, mapa, nombre):
        while True:
            print(f"--- Posición {nombre} ---")
            # Pedir posicion
            fila, col = self.pedir_numero("- Fila: "), self.pedir_numero("- Columna: ")

            # Verificar que este dentro de la dimension
            if self.validar_celda(mapa, fila, col):
                return fila, col
            
            print("⚠️  Posición fuera de la matriz. Intenta de nuevo.")

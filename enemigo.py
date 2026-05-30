import pygame

VERDE = (0, 255, 0)


class Enemigo:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.ancho = 30
        self.alto = 20

    def dibujar(self, pantalla):
        pygame.draw.rect(pantalla, VERDE, (self.x, self.y, self.ancho, self.alto))


def crear_cuadricula(filas, columnas):
    enemigos = []
    for fila in range(filas):
        for columna in range(columnas):
            x = columna * 50 + 40   # 50 = ancho enemigo + separación
            y = fila * 40 + 50      # 40 = alto enemigo + separación
            enemigos.append(Enemigo(x, y))
    return enemigos

def mover_enemigos(enemigos, direccion, velocidad=1):
    # Mover todos en la dirección actual
    for e in enemigos:
        e.x += direccion * velocidad

    # Comprobar si alguno tocó un borde
    toco_borde = False
    for e in enemigos:
        if e.x <= 0 or e.x + e.ancho >= 400:
            toco_borde = True
            break

    # Si tocó borde → bajar todos y cambiar dirección
    if toco_borde:
        for e in enemigos:
            e.y += 20
        direccion = -direccion

    return direccion
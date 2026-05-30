import pygame

ROJO = (255, 50, 50)
VELOCIDAD_DISPARO = 7


class Disparo:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.ancho = 4
        self.alto = 10

    def mover(self):
        self.y -= VELOCIDAD_DISPARO  # sube hacia arriba

    def fuera_de_pantalla(self, alto_pantalla):
        return self.y < 0

    def dibujar(self, pantalla):
        pygame.draw.rect(pantalla, ROJO, (self.x - 2, self.y, self.ancho, self.alto))


def mover_disparos(disparos, alto_pantalla):
    """Mueve todos los disparos y elimina los que salen de pantalla."""
    for d in disparos:
        d.mover()
    disparos[:] = [d for d in disparos if not d.fuera_de_pantalla(alto_pantalla)]


def dibujar_disparos(disparos, pantalla):
    for d in disparos:
        d.dibujar(pantalla)


def comprobar_colisiones(disparos, enemigos):
    disparos_a_eliminar = []
    enemigos_a_eliminar = []

    for d in disparos:
        rect_disparo = pygame.Rect(d.x - 2, d.y, d.ancho, d.alto)
        for e in enemigos:
            rect_enemigo = pygame.Rect(e.x, e.y, e.ancho, e.alto)
            if rect_disparo.colliderect(rect_enemigo):
                disparos_a_eliminar.append(d)
                enemigos_a_eliminar.append(e)

    disparos[:] = [d for d in disparos if d not in disparos_a_eliminar]
    enemigos[:] = [e for e in enemigos if e not in enemigos_a_eliminar]
    return len(enemigos_a_eliminar)  # devuelve cuántos enemigos se eliminaron
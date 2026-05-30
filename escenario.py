import pygame
import random

NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)


def crear_estrellas(cantidad, ancho, alto):
    """Genera una lista de posiciones aleatorias para las estrellas."""
    estrellas = []
    for _ in range(cantidad):
        x = random.randint(0, ancho)
        y = random.randint(0, alto)
        estrellas.append((x, y))
    return estrellas


def dibujar_escenario(pantalla, estrellas):
    """Dibuja el fondo negro y las estrellas."""
    pantalla.fill(NEGRO)
    for (x, y) in estrellas:
        pygame.draw.circle(pantalla, BLANCO, (x, y), 1)


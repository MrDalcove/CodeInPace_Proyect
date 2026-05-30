import pygame
 
BLANCO = (255, 255, 255)
AZUL_CLARO = (173, 216, 230)
AMARILLO = (255, 255, 0)
 
VELOCIDAD = 5
 
 
class Jugador:
    def __init__(self, ancho_pantalla, alto_pantalla):
        self.x = ancho_pantalla / 2
        self.y = alto_pantalla - 40
        self.ancho = 30
        self.alto = 20
        self.ancho_pantalla = ancho_pantalla
 
    def mover(self, teclas):
        if teclas[pygame.K_LEFT]:
            self.x -= VELOCIDAD
        if teclas[pygame.K_RIGHT]:
            self.x += VELOCIDAD
 
        # Límites
        if self.x < self.ancho / 2:
            self.x = self.ancho / 2
        if self.x > self.ancho_pantalla - self.ancho / 2:
            self.x = self.ancho_pantalla - self.ancho / 2
 
    def dibujar(self, pantalla):
        x = int(self.x)
        y = int(self.y)
        # Cuerpo
        pygame.draw.rect(pantalla, BLANCO, (x - 15, y - 10, 30, 20))
        # Cañón
        pygame.draw.rect(pantalla, AZUL_CLARO, (x - 5, y - 20, 10, 10))
        # Motor izquierdo
        pygame.draw.rect(pantalla, AMARILLO, (x - 15, y + 5, 8, 5))
        # Motor derecho
        pygame.draw.rect(pantalla, AMARILLO, (x + 7, y + 5, 8, 5))
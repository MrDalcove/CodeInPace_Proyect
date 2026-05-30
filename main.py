import pygame
from escenario import crear_estrellas, dibujar_escenario
from Jugador import Jugador
from Disparo import Disparo, mover_disparos, dibujar_disparos, comprobar_colisiones
from enemigo import Enemigo, crear_cuadricula, mover_enemigos


ANCHO = 400
ALTO = 400
FPS = 60


def main():
    pygame.init()
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Space Invaders")
    reloj = pygame.time.Clock()

    fuente = pygame.font.SysFont("Arial", 24)
    fuente_grande = pygame.font.SysFont("Arial", 40, bold=True)

    estrellas = crear_estrellas(80, ANCHO, ALTO)

    # --- Pantalla de inicio ---
    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                return
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    esperando = False

        pantalla.fill((0, 0, 0))
        titulo = fuente_grande.render("SPACE INVADERS", True, (255, 255, 255))
        linea1 = fuente.render("Pulsa ESPACIO para jugar", True, (150, 150, 150))
        linea2 = fuente.render("Press Space to play", True, (150, 150, 150))
        pantalla.blit(titulo, (ANCHO // 2 - titulo.get_width() // 2, 150))
        pantalla.blit(linea1, (ANCHO // 2 - linea1.get_width() // 2, 220))
        pantalla.blit(linea2, (ANCHO // 2 - linea2.get_width() // 2, 250))
        pygame.display.flip()
        reloj.tick(FPS)

    # --- Inicializar partida ---
    jugador = Jugador(ANCHO, ALTO)
    disparos = []
    enemigos = crear_cuadricula(filas=3, columnas=6)
    direccion = 1
    puntos = 0
    puntos_final = 0
    game_over = False
    victoria = False
    tiempo_inicio = pygame.time.get_ticks()  # empieza DESPUÉS del menú

    # --- Bucle principal ---
    jugando = True
    while jugando:
        # 1) Eventos
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                jugando = False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    nuevo = Disparo(jugador.x, jugador.y - 20)
                    disparos.append(nuevo)

        # 2) Actualizar
        teclas = pygame.key.get_pressed()
        jugador.mover(teclas)
        mover_disparos(disparos, ALTO)
        direccion = mover_enemigos(enemigos, direccion)

        eliminados = comprobar_colisiones(disparos, enemigos)
        puntos += eliminados * 10
        segundos = (pygame.time.get_ticks() - tiempo_inicio) // 1000
        puntos_final = max(0, puntos - segundos)

        # Game Over: algún enemigo llega abajo
        for e in enemigos:
            if e.y + e.alto >= jugador.y:
                jugando = False
                game_over = True
                break

        # Victoria: no quedan enemigos
        if len(enemigos) == 0:
            jugando = False
            victoria = True

        # 3) Dibujar
        dibujar_escenario(pantalla, estrellas)
        jugador.dibujar(pantalla)
        for enemigo in enemigos:
            enemigo.dibujar(pantalla)
        dibujar_disparos(disparos, pantalla)
        texto = fuente.render(f"Puntos: {puntos_final}", True, (255, 255, 255))
        pantalla.blit(texto, (10, 10))
        pygame.display.flip()
        reloj.tick(FPS)

    # --- Pantalla de Game Over ---
    if game_over:
        esperando_final = True
        while esperando_final:
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    return
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_SPACE:
                        esperando_final = False

            pantalla.fill((0, 0, 0))
            texto_go = fuente_grande.render("GAME OVER", True, (255, 50, 50))
            texto_pts = fuente.render(f"Puntuacion final: {puntos_final}", True, (255, 255, 255))
            texto_reiniciar = fuente.render("Pulsa ESPACIO para reiniciar", True, (150, 150, 150))
            pantalla.blit(texto_go, (ANCHO // 2 - texto_go.get_width() // 2, 140))
            pantalla.blit(texto_pts, (ANCHO // 2 - texto_pts.get_width() // 2, 210))
            pantalla.blit(texto_reiniciar, (ANCHO // 2 - texto_reiniciar.get_width() // 2, 260))
            pygame.display.flip()
            reloj.tick(FPS)

    # --- Pantalla de Victoria ---
    if victoria:
        esperando_final = True
        while esperando_final:
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    return
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_SPACE:
                        esperando_final = False

            pantalla.fill((0, 0, 0))
            texto_vic = fuente_grande.render("¡HAS GANADO!", True, (0, 255, 0))
            texto_pts = fuente.render(f"Puntuacion final: {puntos_final}", True, (255, 255, 255))
            texto_reiniciar = fuente.render("Pulsa ESPACIO para salir", True, (150, 150, 150))
            pantalla.blit(texto_vic, (ANCHO // 2 - texto_vic.get_width() // 2, 140))
            pantalla.blit(texto_pts, (ANCHO // 2 - texto_pts.get_width() // 2, 210))
            pantalla.blit(texto_reiniciar, (ANCHO // 2 - texto_reiniciar.get_width() // 2, 260))
            pygame.display.flip()
            reloj.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
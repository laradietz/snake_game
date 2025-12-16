import pygame
import random
import os

pygame.init()

ANCHO, ALTO = 800, 500
TAM = 20
FPS_INICIAL = 10
VENTANA = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Snake PRO 🐍")

FONDO = (15, 15, 15)
VIBORA = (0, 255, 170)
COMIDA = (255, 70, 70)
TEXTO = (220, 220, 220)
PARED = (80, 80, 80)
PARTICULA = (255, 255, 120)

FUENTE = pygame.font.SysFont("consolas", 26)
FUENTE_GRANDE = pygame.font.SysFont("consolas", 48)
RELOJ = pygame.time.Clock()

ARCHIVO_RECORD = "record.txt"

# ---------- UTIL ----------
def cargar_record():
    if os.path.exists(ARCHIVO_RECORD):
        return int(open(ARCHIVO_RECORD).read())
    return 0

def guardar_record(v):
    open(ARCHIVO_RECORD, "w").write(str(v))

def texto(msg, fuente, color, x, y, centro=False):
    t = fuente.render(msg, True, color)
    r = t.get_rect()
    if centro:
        r.center = (x, y)
    else:
        r.topleft = (x, y)
    VENTANA.blit(t, r)

def nueva_comida():
    return [
        random.randint(1, (ANCHO // TAM) - 2) * TAM,
        random.randint(1, (ALTO // TAM) - 2) * TAM
    ]

# ---------- PARTICULAS ----------
class Particula:
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.vx = random.uniform(-2, 2)
        self.vy = random.uniform(-2, 2)
        self.vida = random.randint(10, 20)
        self.radio = random.randint(2, 4)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vida -= 1

    def draw(self):
        pygame.draw.circle(
            VENTANA,
            PARTICULA,
            (int(self.x), int(self.y)),
            self.radio
        )

# ---------- JUEGO ----------
def juego():
    x = (ANCHO // 2) // TAM * TAM
    y = (ALTO // 2) // TAM * TAM
    dx, dy = TAM, 0
    cuerpo = [[x, y]]
    largo = 1

    comida = nueva_comida()
    fps = FPS_INICIAL
    record = cargar_record()
    particulas = []

    game_over = False
    pausado = False

    while True:
        RELOJ.tick(fps if not pausado else 5)
        VENTANA.fill(FONDO)

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                quit()

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_p and not game_over:
                    pausado = not pausado

                if not pausado and not game_over:
                    if e.key == pygame.K_UP and dy == 0:
                        dx, dy = 0, -TAM
                    if e.key == pygame.K_DOWN and dy == 0:
                        dx, dy = 0, TAM
                    if e.key == pygame.K_LEFT and dx == 0:
                        dx, dy = -TAM, 0
                    if e.key == pygame.K_RIGHT and dx == 0:
                        dx, dy = TAM, 0

                if game_over and e.key == pygame.K_RETURN:
                    return

        if not pausado and not game_over:
            x += dx
            y += dy
            cabeza = [x, y]
            cuerpo.append(cabeza)
            if len(cuerpo) > largo:
                cuerpo.pop(0)

            if (
                x < TAM or x > ANCHO - TAM * 2 or
                y < TAM or y > ALTO - TAM * 2 or
                cabeza in cuerpo[:-1]
            ):
                game_over = True
                if largo - 1 > record:
                    guardar_record(largo - 1)

            if cabeza == comida:
                comida = nueva_comida()
                largo += 1
                fps += 0.4
                for _ in range(15):
                    particulas.append(
                        Particula(x + TAM // 2, y + TAM // 2)
                    )

        for p in particulas[:]:
            p.update()
            p.draw()
            if p.vida <= 0:
                particulas.remove(p)

        # Bordes
        pygame.draw.rect(VENTANA, PARED, (0, 0, ANCHO, TAM))
        pygame.draw.rect(VENTANA, PARED, (0, ALTO - TAM, ANCHO, TAM))
        pygame.draw.rect(VENTANA, PARED, (0, 0, TAM, ALTO))
        pygame.draw.rect(VENTANA, PARED, (ANCHO - TAM, 0, TAM, ALTO))

        pygame.draw.rect(VENTANA, COMIDA, (*comida, TAM, TAM), border_radius=6)
        for b in cuerpo:
            pygame.draw.rect(VENTANA, VIBORA, (*b, TAM, TAM), border_radius=6)

        texto(f"Puntaje: {largo-1}", FUENTE, TEXTO, 20, 20)
        texto(f"Récord: {record}", FUENTE, TEXTO, 20, 50)

        if pausado:
            texto("PAUSA", FUENTE_GRANDE, (255, 255, 0), ANCHO//2, ALTO//2, True)

        if game_over:
            texto("GAME OVER", FUENTE_GRANDE, COMIDA, ANCHO//2, ALTO//2 - 20, True)
            texto("ENTER - Menú", FUENTE, TEXTO, ANCHO//2, ALTO//2 + 30, True)

        pygame.display.update()

# ---------- MENU ----------
def menu():
    while True:
        VENTANA.fill(FONDO)
        texto("SNAKE PRO", FUENTE_GRANDE, VIBORA, ANCHO//2, ALTO//2 - 80, True)
        texto("ENTER - Jugar", FUENTE, TEXTO, ANCHO//2, ALTO//2, True)
        texto("ESC - Salir", FUENTE, TEXTO, ANCHO//2, ALTO//2 + 40, True)

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                quit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_RETURN:
                    juego()
                if e.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()

        pygame.display.update()
        RELOJ.tick(60)

menu()


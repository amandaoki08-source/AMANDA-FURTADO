import pygame
import random
import sys

# Configurações
LARGURA, ALTURA = 600, 700
FPS = 60
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
AZUL = (0, 180, 255)
VERMELHO = (255, 50, 50)
AMARELO = (255, 220, 0)
CINZA = (40, 40, 60)

pygame.init()
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Nave Espacial")
clock = pygame.time.Clock()
fonte = pygame.font.SysFont("consolas", 22)
fonte_grande = pygame.font.SysFont("consolas", 42, bold=True)


class Nave:
    def __init__(self):
        self.largura = 50
        self.altura = 40
        self.x = LARGURA // 2 - 25
        self.y = ALTURA - 80
        self.vel = 6
        self.vida = 3
        self.cor = AZUL

    def mover(self, teclas):
        if teclas[pygame.K_LEFT] and self.x > 0:
            self.x -= self.vel
        if teclas[pygame.K_RIGHT] and self.x < LARGURA - self.largura:
            self.x += self.vel

    def desenhar(self, tela):
        pygame.draw.rect(tela, self.cor, (self.x, self.y + 15, self.largura, 25), border_radius=5)
        pygame.draw.polygon(tela, BRANCO, [
            (self.x + 25, self.y),
            (self.x + 10, self.y + 20),
            (self.x + 40, self.y + 20)
        ])
        pygame.draw.rect(tela, AMARELO, (self.x + 5, self.y + 38, 12, 6), border_radius=3)
        pygame.draw.rect(tela, AMARELO, (self.x + 33, self.y + 38, 12, 6), border_radius=3)

    def rect(self):
        return pygame.Rect(self.x, self.y, self.largura, self.altura)


class Tiro:
    def __init__(self, x, y, cor=AMARELO, vel=-10, dano=1):
        self.x = x
        self.y = y
        self.vel = vel
        self.cor = cor
        self.dano = dano
        self.largura = 5
        self.altura = 14

    def mover(self):
        self.y += self.vel

    def desenhar(self, tela):
        pygame.draw.rect(tela, self.cor, (self.x, self.y, self.largura, self.altura), border_radius=3)

    def rect(self):
        return pygame.Rect(self.x, self.y, self.largura, self.altura)


class Inimigo:
    def __init__(self):
        self.largura = 44
        self.altura = 36
        self.x = random.randint(0, LARGURA - self.largura)
        self.y = random.randint(-120, -40)
        self.vel = random.uniform(1.5, 3.5)
        self.vida = 2
        self.cor = VERMELHO
        self.timer_tiro = random.randint(60, 180)

    def mover(self):
        self.y += self.vel

    def desenhar(self, tela):
        pygame.draw.ellipse(tela, self.cor, (self.x, self.y + 10, self.largura, 20))
        pygame.draw.ellipse(tela, (200, 80, 80), (self.x + 10, self.y, self.largura - 20, 18))
        pygame.draw.circle(tela, BRANCO, (self.x + 22, self.y + 9), 5)
        pygame.draw.circle(tela, PRETO, (self.x + 22, self.y + 9), 2)

    def rect(self):
        return pygame.Rect(self.x, self.y, self.largura, self.altura)

    def atirar(self):
        self.timer_tiro -= 1
        if self.timer_tiro <= 0:
            self.timer_tiro = random.randint(90, 200)
            return Tiro(self.x + self.largura // 2, self.y + self.altura, VERMELHO, vel=5)
        return None


class Estrela:
    def __init__(self):
        self.x = random.randint(0, LARGURA)
        self.y = random.randint(0, ALTURA)
        self.vel = random.uniform(0.5, 2)
        self.tam = random.randint(1, 3)

    def mover(self):
        self.y += self.vel
        if self.y > ALTURA:
            self.y = 0
            self.x = random.randint(0, LARGURA)

    def desenhar(self, tela):
        pygame.draw.circle(tela, BRANCO, (int(self.x), int(self.y)), self.tam)


def texto(tela, msg, x, y, cor=BRANCO, grande=False):
    f = fonte_grande if grande else fonte
    surf = f.render(msg, True, cor)
    tela.blit(surf, (x, y))


def tela_inicial(tela, estrelas):
    while True:
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if ev.type == pygame.KEYDOWN and ev.key == pygame.K_RETURN:
                return
        tela.fill(CINZA)
        for e in estrelas:
            e.mover()
            e.desenhar(tela)
        texto(tela, "NAVE ESPACIAL", LARGURA // 2 - 175, 200, AZUL, grande=True)
        texto(tela, "< > para mover     ESPACO para atirar", LARGURA // 2 - 205, 310)
        texto(tela, "Destrua os inimigos antes que te peguem!", LARGURA // 2 - 220, 350)
        texto(tela, "Pressione ENTER para comecar", LARGURA // 2 - 160, 430, AMARELO)
        pygame.display.flip()
        clock.tick(FPS)


def tela_fim(tela, estrelas, pontos, vitoria=False):
    while True:
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if ev.type == pygame.KEYDOWN and ev.key == pygame.K_RETURN:
                return True
            if ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
        tela.fill(CINZA)
        for e in estrelas:
            e.mover()
            e.desenhar(tela)
        msg = "VOCE VENCEU!" if vitoria else "GAME OVER"
        cor = AMARELO if vitoria else VERMELHO
        texto(tela, msg, LARGURA // 2 - 160, 240, cor, grande=True)
        texto(tela, f"Pontuacao: {pontos}", LARGURA // 2 - 90, 330, BRANCO)
        texto(tela, "ENTER = Jogar de novo   ESC = Sair", LARGURA // 2 - 200, 400, AZUL)
        pygame.display.flip()
        clock.tick(FPS)


def jogar():
    nave = Nave()
    tiros_nave = []
    tiros_inimigos = []
    inimigos = []
    estrelas = [Estrela() for _ in range(80)]
    pontos = 0
    nivel = 1
    spawn_timer = 0
    spawn_intervalo = 80
    max_inimigos = 6
    cooldown_tiro = 0

    tela_inicial(tela, estrelas)

    rodando = True
    while rodando:
        clock.tick(FPS)

        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        teclas = pygame.key.get_pressed()
        nave.mover(teclas)

        cooldown_tiro -= 1
        if teclas[pygame.K_SPACE] and cooldown_tiro <= 0:
            tiros_nave.append(Tiro(nave.x + nave.largura // 2 - 2, nave.y))
            cooldown_tiro = 18

        spawn_timer += 1
        if spawn_timer >= spawn_intervalo and len(inimigos) < max_inimigos:
            inimigos.append(Inimigo())
            spawn_timer = 0

        for e in estrelas:
            e.mover()
        for t in tiros_nave:
            t.mover()
        for t in tiros_inimigos:
            t.mover()
        for i in inimigos:
            i.mover()
            tiro = i.atirar()
            if tiro:
                tiros_inimigos.append(tiro)

        for t in tiros_nave[:]:
            for i in inimigos[:]:
                if t.rect().colliderect(i.rect()):
                    i.vida -= t.dano
                    if t in tiros_nave:
                        tiros_nave.remove(t)
                    if i.vida <= 0:
                        inimigos.remove(i)
                        pontos += 10
                    break

        for t in tiros_inimigos[:]:
            if t.rect().colliderect(nave.rect()):
                nave.vida -= 1
                tiros_inimigos.remove(t)
                if nave.vida <= 0:
                    if tela_fim(tela, estrelas, pontos):
                        jogar()
                    return

        for i in inimigos[:]:
            if i.y > ALTURA:
                nave.vida -= 1
                inimigos.remove(i)
                if nave.vida <= 0:
                    if tela_fim(tela, estrelas, pontos):
                        jogar()
                    return

        tiros_nave = [t for t in tiros_nave if t.y > -20]
        tiros_inimigos = [t for t in tiros_inimigos if t.y < ALTURA + 20]

        if pontos >= nivel * 100:
            nivel += 1
            spawn_intervalo = max(30, spawn_intervalo - 10)
            max_inimigos = min(12, max_inimigos + 1)

        if pontos >= 300:
            tela_fim(tela, estrelas, pontos, vitoria=True)
            jogar()
            return

        tela.fill(CINZA)
        for e in estrelas:
            e.desenhar(tela)
        nave.desenhar(tela)
        for t in tiros_nave:
            t.desenhar(tela)
        for t in tiros_inimigos:
            t.desenhar(tela)
        for i in inimigos:
            i.desenhar(tela)

        texto(tela, f"Pontos: {pontos}", 10, 10, AMARELO)
        texto(tela, f"Vidas: {nave.vida}", 10, 35)
        texto(tela, f"Nivel: {nivel}", LARGURA - 110, 10, AZUL)

        pygame.display.flip()


jogar()
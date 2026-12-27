import pygame

KIERUNKI = {
    0: (0,-1), #góra
    1: (1,0), #prawo
    2: (0,1), #dół
    3: (-1,0) #lewo
    }


class Mrowka:
    def __init__(self, x, y, kierunek = 0):
        self.x = x
        self.y = y
        self.kierunek = kierunek

    def krok(self, siatka):
        wysokosc = len(siatka)
        szerokosc = len(siatka[0])

        kolor = siatka[self.y][self.x]

        if kolor == 0:
            self.kierunek = (self.kierunek + 1) % 4
        else:
            self.kierunek = (self.kierunek - 1) % 4

        siatka[self.y][self.x] = 1 - kolor

        dx, dy = KIERUNKI[self.kierunek]
        self.x = (self.x + dx) % szerokosc
        self.y = (self.y + dy) % wysokosc


"""""

def wypisz_plansze(siatka, mrowka):
    symbole_kierunku = {0: "^", 1: ">", 2: "v", 3: "<"}
    for y, wiersz in enumerate(siatka):
        linia = []
        for x, pole in enumerate(wiersz):
            if x == mrowka.x and y == mrowka.y:
                linia.append(symbole_kierunku[mrowka.kierunek])
            else:
                linia.append("#" if pole == 1 else ".")
        print(" ".join(linia))
    print()

for i in range (10):
    mrowka.krok(siatka)
    wypisz_plansze(siatka,mrowka)

"""""

pygame.init()

SZEROKOSC = 60
WYSOKOSC = 60
ROZMIAR_KRATKI = 10

screen = pygame.display.set_mode((SZEROKOSC*ROZMIAR_KRATKI, WYSOKOSC*ROZMIAR_KRATKI))
pygame.display.set_caption("Symulacja Mrówki Langtona")
clock = pygame.time.Clock()

mrowka = Mrowka(SZEROKOSC // 2, WYSOKOSC // 2)

siatka = [[0 for _ in range(SZEROKOSC)] for _ in range(WYSOKOSC)] #siatka[y][x]

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    mrowka.krok(siatka)

    screen.fill((255,255,255))

    for y in range(WYSOKOSC):
        for x in range(SZEROKOSC):
            if siatka[y][x] == 1:
                prostokat = (
                    x * ROZMIAR_KRATKI,
                    y * ROZMIAR_KRATKI,
                    ROZMIAR_KRATKI,
                    ROZMIAR_KRATKI,
                )
                pygame.draw.rect(screen,(0,0,0), prostokat)

    prostokat_mrowki = (
        mrowka.x * ROZMIAR_KRATKI,
        mrowka.y * ROZMIAR_KRATKI,
        ROZMIAR_KRATKI,
        ROZMIAR_KRATKI,
    )
    pygame.draw.rect(screen, (220, 30, 30), prostokat_mrowki)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

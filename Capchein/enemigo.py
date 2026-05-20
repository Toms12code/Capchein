import pygame


class Julian:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.ancho = 60
        self.alto = 60
        self.velocidad = 3
        self.color = "red"
        self.rect = pygame.Rect(self.x, self.y, self.ancho, self.alto)
        self.vida = 3
        self.imagen = pygame.image.load("Capchein/media/damn.png")
        self.imagen = pygame.transform.scale(self.imagen, (self.ancho, self.alto))

    def dibujar(self, ventana):
        self.rect = pygame.Rect(self.x, self.y, self.ancho, self.alto)
        ventana.blit(self.imagen, self.rect)


    def movimiento (self):
        self.y -= self.velocidad
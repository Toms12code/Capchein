import pygame


class jorge:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.ancho = 50
        self.alto = 50
        self.velocidad = 6
        self.color = "green"
        self.rect = pygame.Rect(self.x, self.y, self.ancho, self.alto)
        self.imagen = pygame.image.load("Capchein/media/nacho.png")
        self.imagen = pygame.transform.scale(self.imagen, (self.ancho, self.alto)) 
    def dibujar(self, ventana):
        self.rect = pygame.Rect(self.x, self.y, self.ancho, self.alto)
        ventana.blit(self.imagen, self.rect)
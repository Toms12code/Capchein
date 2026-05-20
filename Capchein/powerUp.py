import pygame


class PowerUp:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.ancho = 40
        self.alto = 40
        self.velocidad = 3
        self.color = "green"
        self.rect = pygame.Rect(self.x, self.y, self.ancho, self.alto)
        #self.imagen = pygame.image.load("Capchein/media/powerup.png")
        #self.imagen = pygame.transform.scale(self.imagen, (self.ancho, self.alto))

    def dibujar(self, ventana):
        self.rect = pygame.Rect(self.x, self.y, self.ancho, self.alto)
        pygame.draw.rect(ventana, self.color, self.rect)
        #ventana.blit(self.imagen, self.rect)


    def movimiento (self):
        self.y -= self.velocidad
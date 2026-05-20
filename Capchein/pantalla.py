
import pygame
from personaje import jorge
from enemigo import Julian
from balas import Bala
from powerUp import PowerUp

import random


pygame.init()


ANCHO = 1000
ALTO = 800
VENTANA = pygame.display.set_mode((ANCHO, ALTO))
FPS = 100
FUENTE = pygame.font.SysFont("Comic Sans", 30)


jugando = True

jorge = jorge(450, 50)

reloj = pygame.time.Clock()

vida = 5
puntos = 0

tiempoPast = 0
timpoEntreJulianes = 500

tiempoPastPowerUp = 0
tiempoEntrePowerUps = 500


julianes = []
balas = []
powerUps = []

lastBala = 0
tiempoEntreBalas = 500

julianes.append(Julian(ANCHO/2, 800))

def crearBala():
        
        global lastBala

        if pygame.time.get_ticks() - lastBala > tiempoEntreBalas:
            balas.append(Bala(jorge.rect.centerx, jorge.rect.centery))
            lastBala = pygame.time.get_ticks()




def gestionar_teclas(teclas):
       # if teclas[pygame.K_w]:
       #         jorge.y -= jorge.velocidad
       #if teclas[pygame.K_s]:
       #         jorge.y += jorge.velocidad
        if teclas[pygame.K_d]:
                jorge.x += jorge.velocidad
        if teclas[pygame.K_a]:
                jorge.x -= jorge.velocidad       
        if teclas[pygame.K_SPACE]:
                crearBala()         

while jugando and vida > 0:

    tiempoPast += reloj.tick(FPS)

    if tiempoPast > timpoEntreJulianes:
        julianes.append(Julian(random.randint(0,ANCHO),800))
        tiempoPast = 0


    tiempoPastPowerUp += reloj.tick(FPS)

    if tiempoPastPowerUp > tiempoEntrePowerUps:
        powerUps.append(PowerUp(random.randint(0,ANCHO),800))
        tiempoPastPowerUp = 0

    eventos = pygame.event.get()

    teclas = pygame.key.get_pressed()  

    textoVida = FUENTE.render(f"Vida: {vida}", True, "white")
    textoPoints = FUENTE.render(f"Puntos: {puntos}", True, "white")

    gestionar_teclas(teclas)

    for evento in eventos:
        if evento.type == pygame.QUIT:
            jugando = False

    VENTANA.fill("black")
    jorge.dibujar(VENTANA)
    
    
    for enemigo in julianes:
        enemigo.dibujar(VENTANA)
        enemigo.movimiento()


        if pygame.Rect.colliderect(jorge.rect, enemigo.rect):
            vida -= 1
            print("vida: ", vida)
            julianes.remove(enemigo)

        
        if enemigo.y + enemigo.alto < 0:
             julianes.remove(enemigo)

        
        for bala in balas:
            if pygame.Rect.colliderect(bala.rect, enemigo.rect):
                enemigo.vida -= 1
                balas.remove(bala)

        
        for powerUp in powerUps:
            if pygame.Rect.colliderect(jorge.rect, powerUp.rect):
               vida += 1 
            powerUps.remove(powerUp)
                    


        if enemigo.vida == 0:
            julianes.remove(enemigo)
            puntos += 1
            
             
    for bala in balas:
            bala.dibujar(VENTANA)
            bala.movimiento()

    for powerUp in powerUps:
            powerUp.dibujar(VENTANA)
            powerUp.movimiento()
    
    
    
    VENTANA.blit(textoVida, (10, 10))
    VENTANA.blit(textoPoints, (10, 50))
    pygame.display.update()
    
pygame.quit()

#nombre = input("Ingresa tu nombre: ")

#with open('high-score.txt', 'a') as archivo:
        #  archivo.write(f"{nombre}: {puntos}\n")

#print(f"El puntaje final de {nombre} es: {puntos}")

quit()
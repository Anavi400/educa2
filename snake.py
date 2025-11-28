import pygame
import sys
import random

pygame.init()

pygame.display.set_caption("Juego de la Serpiente")

Ancho, Alto = 800, 800                                          #Medidas de la ventana
tamaño_bloque  = 50                                             #Tamaño de cada bloque
Fuente = pygame.font.SysFont("comicsans", tamaño_bloque*2)                 
Ventana = pygame.display.set_mode((800, 800))                   #Tamaño de la ventana
clock = pygame.time.Clock()                                     #Controlador de FPS

class Serpiente:                                               #Clase para la serpiente
    def __init__(self):
        self_x, self_y = tamaño_bloque, tamaño_bloque          #Posición inicial de la serpiente
        self.xdir = tamaño_bloque
        self.ydir = 0
        self.cabeza = pygame.Rect(self_x, self_y, tamaño_bloque, tamaño_bloque)  #Rectángulo que representa la cabeza
        self.cuerpo = [pygame.Rect(self_x - tamaño_bloque, self_y, tamaño_bloque, tamaño_bloque)]
        self.dead = False                                      #Estado de la serpiente (viva o muerta)

    def mover(self):
        # mueve la cabeza y el cuerpo (básico, sin colisiones ni crecimiento)
        nueva = self.cabeza.copy()
        nueva.x += self.xdir
        nueva.y += self.ydir
        self.cuerpo.insert(0, nueva)
        self.cabeza = nueva
        self.cuerpo.pop()

def draw_grid():      #Dibuja una cuadrícula en la ventana
    for x in range(0, Ancho, tamaño_bloque):
        for y in range(0, Alto, tamaño_bloque):
            rect = pygame.Rect(x, y, tamaño_bloque, tamaño_bloque)  #Crea un rectángulo en la posición (x, y) con el tamaño especificado
            pygame.draw.rect(Ventana, (40, 40, 40), rect, 1)        #Dibuja el rectángulo en la pantalla

draw_grid()

serpiente = Serpiente()  #Crea una instancia de la clase Serpiente

while True:
    for event in pygame.event.get():        #Por cada evento en la cola de eventos
        if event.type == pygame.QUIT:       #Si el tipo de evento es cerrar la ventana
            pygame.quit() 
            sys.exit()                      #Salir del programa
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                serpiente.xdir = 0; serpiente.ydir = -tamaño_bloque
            elif event.key == pygame.K_DOWN:
                serpiente.xdir = 0; serpiente.ydir = tamaño_bloque
            elif event.key == pygame.K_LEFT:
                serpiente.xdir = -tamaño_bloque; serpiente.ydir = 0
            elif event.key == pygame.K_RIGHT:
                serpiente.xdir = tamaño_bloque; serpiente.ydir = 0

    Ventana.fill((0, 0, 0))  # limpiar pantalla antes de dibujar
    draw_grid()

    serpiente.mover()  # actualizar posición

    pygame.draw.rect(Ventana, "green", serpiente.cabeza)                            #Dibuja la cabeza de la serpiente
    
    for square in serpiente.cuerpo:          
        pygame.draw.rect(Ventana, (0, 255, 0), square)  
    
    pygame.display.flip()
    clock.tick(10)


import pygame
import sys
import random

pygame.init()
block_size  = 50                                            #Tamaño de cada bloque
Alto, Ancho = 800, 800                                      #Medidas de la ventana
font = pygame.font.SysFont("arial", block_size*2)
screen = pygame.display.set_mode((Ancho, Alto))             #Tamaño de la ventana
pygame.display.set_caption("Juego de la Serpiente")
clock = pygame.time.Clock()                                 #Controlador de FPS


class Snake:
    def __init__(self):
        self_x, self_y = block_size, block_size                          #Posición inicial de la serpiente
        self.xdir = 1
        self.ydir = 0
        self.head = pygame.Rect(self_x, self_y, block_size, block_size)  #Rectángulo que representa la cabeza
        self.body = [pygame.Rect(self_x - block_size, self_y, block_size, block_size)]
        self.dead = False                                                #Estado de la serpiente (viva o muerta)

    def update(self):
        global dot                                          #comprobar colisiones con el cuerpo y los bordes

        for square in self.body:
            if self.head.x == square.x and self.head.y == square.y:
                self.dead = True
            if self.head.x not in range(0, Ancho) or self.head.y not in range(0, Alto):
                self.dead = True
        
        if self.dead:
            self_x, self_y = block_size, block_size        # reiniciar posición y estado
            self.head = pygame.Rect(self_x, self_y, block_size, block_size)  #Rectángulo que representa la cabeza
            self.body = [pygame.Rect(self_x - block_size, self_y, block_size, block_size)]
            self.xdir = 1
            self.ydir = 0
            self.dead = False
            dot = Dot()  # reiniciar punto
        
        # guardar copia de la cabeza anterior, mover cabeza y actualizar cuerpo sin compartir referencias
        prev_head = self.head.copy()
        self.head.x += self.xdir * block_size
        self.head.y += self.ydir * block_size
        # insertar la copia anterior como primer segmento y eliminar el último para simular movimiento
        self.body.insert(0, prev_head)
        self.body.pop()

class Dot: 
    def __init__(self):
        self.x = int(random.randint(0,Ancho)/block_size) * block_size
        self.y = int(random.randint(0,Alto)/block_size) * block_size
        self.rect = pygame.Rect(self.x, self.y, block_size, block_size) 

    def update(self):
        pygame.draw.rect(screen, (255,0,0), self.rect)

def draw_grid():                                              #Dibuja una cuadrícula en la ventana
    for x in range(0, Ancho, block_size):
        for y in range(0, Alto, block_size):
            rect = pygame.Rect(x, y, block_size, block_size)  #Crea un rectángulo en la posición (x, y) con el tamaño especificado
            pygame.draw.rect(screen, (40, 40, 40), rect, 1)   #Dibuja el rectángulo en la pantalla

score = font.render("Puntaje: 0", True, (255, 255, 255))
score_rect = score.get_rect(center = (Ancho/1.4, Alto/20))

draw_grid()

snake = Snake()  #Crea una instancia de la clase Serpiente
dot = Dot()      #Crea una instancia de la clase Dot 

while True:
    for event in pygame.event.get():        #Por cada evento en la cola de eventos
        if event.type == pygame.QUIT:       #Si el tipo de evento es cerrar la ventana
            pygame.quit() 
            sys.exit()                      #Salir del programa
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                snake.xdir = 0
                snake.ydir = 1
            elif event.key == pygame.K_UP:
                snake.xdir = 0
                snake.ydir = -1
            elif event.key == pygame.K_LEFT:
                snake.xdir = -1
                snake.ydir = 0
            elif event.key == pygame.K_RIGHT:
                snake.xdir = 1
                snake.ydir = 0
    
    snake.update()

    screen.fill((0, 0, 0))  # limpiar pantalla con tupla RGB
    draw_grid()

    dot.update()  # llamar al método sobre la instancia

    score = font.render(f"{len(snake.body) + 1}", True, (255, 255, 255))

    pygame.draw.rect(screen, (0, 255, 0), snake.head)  #Dibuja la cabeza de la serpiente
    for square in snake.body:
        pygame.draw.rect(screen, (0, 255, 0), square)  #Dibuja cada segmento del cuerpo de la serpiente
    
    screen.blit(score, score_rect)

    if snake.head.x == dot.x and snake.head.y == dot.y:
        snake.body.append(pygame.Rect(square.x, square.y, block_size, block_size))  # agregar nuevo segmento al cuerpo
        dot = Dot()                                    #Crear un nuevo punto en una posición aleatoria

    pygame.display.update()
    clock.tick(10)
 



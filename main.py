import random

width = 800                                         # Definir tamaño de la pantalla
height = 600

# Actores
player = Actor("player", (400, 500))                # 400, 500 = Posicion en la pantalla
seed = Actor("seed")                                # Forma de establecer objeto, seed = seed (nombre imagen)
bomb = Actor("bomb")

# Variables del Juego
score = 0
gameover = False

def reset_seed():                                   # Definir funcion
    seed.pos = (random.randint(50, width - 50),0)    #Tomar cualquier valor entero entre 50 y Width - 50

def reset_bomb():
    bomb.pos = (random.randint(50, width - 50),0)    #Tomar cualquier valor entero entre 50 y Width - 50

reset_seed()
reset_bomb()

def draw():
    screen.clear()
    screen.fill((30, 30, 40))

    player.draw()
    seed.draw()
    bomb.draw()

    screen.draw.text(f"Puntos: {score}", (10, 10), fontsize=40, color="white")

    if gameover:
        screen.draw.text("GAME OVER", center=(width//2, height//2), fontsize=80, color="red")

def update():
    global score, gameover
    if gameover:
        if keyboard.r:                                # Asignar a una tecla una funcion
            gameover = False
            reset_seed()
            reset_bomb()
            score = 0
        return
    if keyboard.left:
        player.x -= 5                                 # Cambiar eje x de player (moverlo a traves de el eje x)
    if keyboard.right:
        player.x += 5
    
    if player.x < 40:                                 # Que no pueda moverse mas alla de cierta coordenada
        player.x = 40
    if player.x > width - 40:
        player.x = width - 40
    
    move_seed()
    move_bomb()

    check_collision()

def move_seed():
    seed.y += 4                                      
    if seed.y > height:
        reset_seed()
def move_bomb():
    bomb.y += 6                                      # Mas posiciones en menos tiempo (mas rapido)
    if bomb.y > height:
        reset_bomb()

def check_collision():
    global score, gameover
    if player.colliderect(seed):
        score += 1
        reset_seed()
    if player.colliderect(bomb):
        gameover = True
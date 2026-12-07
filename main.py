import pygame
from pathlib import Path
import random
import math

# initialization and window creation
pygame.init()
screen = pygame.display.set_mode((800, 600))

# path mapping
BASE_DIR = Path(__file__).resolve().parent
icon_path = BASE_DIR / "assets" / "spaceship.png"
player_path = BASE_DIR / "assets" / "player.png"
asteroid_path = BASE_DIR / "assets" / "enemy.png"
bg_path = BASE_DIR / "assets" / "background.png"
shots_path = BASE_DIR / "assets" / "projectile_1.png"
big_shot_path = BASE_DIR / "assets" / "projectile_2.png"

# title and icon
pygame.display.set_caption("Asteroid Shooter")
icon = pygame.image.load(str(icon_path))
pygame.display.set_icon(icon)

# background
background = pygame.image.load(str(bg_path))

# score
score = 0
font = pygame.font.Font('freesansbold.ttf', 32)
textX = 10
textY = 10


# player
player_img = pygame.image.load(str(player_path))
playerX = 350
playerY = 480
playerX_change = 0

# enemy
asteroid_img = pygame.image.load(str(asteroid_path))
asteroidX = random.randint(30, 700)
asteroidY = random.randint(50, 150)
asteroidY_change = 1

# normal shots
shots_img = pygame.image.load(str(shots_path))
shotsX = 0
shotsY = 480
shotsY_change = 6
is_shot = False

# big shots
big_shot_img = pygame.image.load(str(big_shot_path))
big_shotX = 0
big_shotY = 480
big_shotY_change = 2
big_shot_state = "ready"


def Player(x, y):
    screen.blit(player_img, (x, y))


def Asteroid(x, y):
    screen.blit(asteroid_img, (x, y))


def Fire_Big_Shot(x, y):
    global big_shot_state
    big_shot_state = "fire"
    screen.blit(big_shot_img, (x + 16, y + 10))


def fire_shot(x, y):
    global is_shot
    is_shot = True
    screen.blit(shots_img, (x + 16, y + 10))


def isCollision(x1, y1, x2, y2, threshold=27):
    distance = math.hypot(x1 - x2, y1 - y2)
    return distance < threshold


def respawn_asteroid():
    global asteroidX, asteroidY
    asteroidX = random.randint(30, 700)
    asteroidY = random.randint(50, 150)

def ShowScore(x, y):
    score_res = font.render("Score : " + str(score), True, (255, 255, 255))
    screen.blit(score_res, (x, y))

# main loop
running = True
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -7
            if event.key == pygame.K_RIGHT:
                playerX_change = 7
            if event.key == pygame.K_UP:
                if big_shot_state == "ready":
                    big_shotX = playerX
                    big_shotY = playerY
                    Fire_Big_Shot(big_shotX, big_shotY)
            if event.key == pygame.K_SPACE:
                if not is_shot:
                    shotsX = playerX
                    shotsY = playerY
                    fire_shot(shotsX, shotsY)

        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                playerX_change = 0

    # boundaries for player
    if playerX >= 700:
        playerX = 700
    elif playerX <= 30:
        playerX = 30

    # big shot movement & collision
    if big_shot_state == "fire":
        Fire_Big_Shot(big_shotX, big_shotY)
        big_shotY -= big_shotY_change

        if isCollision(asteroidX, asteroidY, big_shotX + 16, big_shotY + 10, threshold=36):
            score += 1
            print(score)
            respawn_asteroid()
        elif big_shotY <= -400:
            big_shotY = 480
            big_shot_state = "ready"

    # normal shot movement & collision
    if is_shot:
        fire_shot(shotsX, shotsY)
        shotsY -= shotsY_change

        if isCollision(asteroidX, asteroidY, shotsX + 16, shotsY + 10, threshold=29):
            shotsY = 480
            is_shot = False
            score += 1
            print(score)
            respawn_asteroid()
        elif shotsY <= 0:
            shotsY = 480
            is_shot = False

    # player and enemy updates
    playerX += playerX_change
    asteroidY += asteroidY_change
    if asteroidY > 600:
        respawn_asteroid()

    Asteroid(asteroidX, asteroidY)
    Player(playerX, playerY)
    ShowScore(textX, textY)
    pygame.display.update()
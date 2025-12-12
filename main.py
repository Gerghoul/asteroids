import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print("Starting Asteroids with pygame version: VERSION")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    updatable = pygame.sprite.Group() #objektgruppen ---------------
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    asteroidfields = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    Player.containers = (updatable, drawable)#player gruppieren
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (asteroidfields, updatable)
    Shot.containers = (shots, updatable, drawable)

    player_1 = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))
    asteroid_field_1 = AsteroidField()

    while True: #GAME LOOP--------------------------------
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)#using groups
        for asteroid_x in asteroids:          
            if asteroid_x.collides_with(player_1):#Collision, Game over
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot_x in shots:
                if shot_x.collides_with(asteroid_x):
                    log_event("asteroid_shot")
                    shot_x.kill()
                    asteroid_x.split()
        for item in drawable:#iterate over drawables
            item.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()

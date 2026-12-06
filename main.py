import pygame
import sys

from constants import (
    PLAYER_RADIUS,
    SCREEN_WIDTH,
    SCREEN_HEIGHT
)

from logger import log_state, log_event
from player import Player
from asteroids import Asteroids

from asteroidfield import AsteroidField
from shot import Shot



def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version:{pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    clock = pygame.time.Clock()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    shots = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable)
    Asteroids.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    asteroidfield = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, PLAYER_RADIUS)
    dt = 0.0
    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return


        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            for shots_fired in shots:
                if asteroid.collides_with(shots_fired):
                    log_event("asteroid_shot")
                    shots_fired.kill()
                    asteroid.split()

        screen.fill("black")

        for drawn in drawable:
            drawn.draw(screen)


        pygame.display.flip()
        dt = clock.tick(60) / 1000





if __name__ == "__main__":
    main()

import pygame
from asteroidfield import AsteroidField

from asteroid import Asteroid
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player 


def main():
    print(f"Starting Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


    pygame.init()
    clock = pygame.time.Clock()
    dt = 0


    

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    # Player is the name of the class, not an instance of it
    # This must be done before any Player objects are created
    Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable)
    Asteroid.containers = (asteroids, updatable, drawable)


    asteroid_field = AsteroidField()

    player = Player(x = SCREEN_WIDTH/2, y = SCREEN_HEIGHT/2)






    while(True):
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)

        screen.fill(color="black")
        for d in drawable:
            d.draw(screen)
       









        pygame.display.flip()
        dt = clock.tick(60)/1000



if __name__ == "__main__":
    main()

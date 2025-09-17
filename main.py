import sys
import os
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
 
HIGHSCORE_FILE = "highscore.txt"

def load_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        with open(HIGHSCORE_FILE, "r") as f:
            return int(f.read())
    return 0

def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(score))
   
def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    start_time = pygame.time.get_ticks()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()
    
    Player.containers = (updatable, drawable)

    Shot.containers = (shots, updatable, drawable)
   
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2,)
    
    dt = 0
    
    #update loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        updatable.update(dt)

        elapsed_ms = pygame.time.get_ticks() - start_time
        elapsed_sec = int(elapsed_ms/1000)

        highscore = load_highscore()

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    asteroid.split()
                    shot.kill()
            if asteroid.collides_with(player):
                print("Game over!")
                print(f"Your Score: {elapsed_sec}s")
                if elapsed_sec > highscore:
                    print("New High Score!")
                    save_highscore(elapsed_sec)
                else:
                    print(f"High Score: {highscore}s")
                sys.exit()
        
        #draw loop
        screen.fill("grey")

        font = pygame.font.SysFont(None,36)
        timer_text = font.render(f"Time: {elapsed_sec}s", True, "white")
        screen.blit(timer_text, (10, 10))

       
        for obj in drawable:
            obj.draw(screen)
        
        for shot in shots:
            shot.draw(screen)
        
        pygame.display.flip() 
        dt = clock.tick(60) / 1000

        

        

    


if __name__ == "__main__":
    main()

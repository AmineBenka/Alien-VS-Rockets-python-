import pygame as pg
import random as rd
import time

pg.font.init()

FONT = pg.font.SysFont("comicsans", 30)

INIT_TIME = time.time()

ELAPSED = 0

W, H = 1000, 800

P_W, P_H = 10, 20

P_SPEED = 5

WIN = pg.display.set_mode((W,H))

pg.display.set_caption("First Game")

clock = pg.time.Clock()

def draw(player, t):

    WIN.fill("black")
    
    time_text = FONT.render(f"Time: {t}s", 1, "white")
    
    WIN.blit(time_text, (10, 10))
    
    pg.draw.rect(WIN, "blue", player)
    
    pg.display.update()

def main():
    run = True
    
    PLAYER = pg.Rect(400, H - P_H, P_W, P_H)
    
    while run:
        
        ELAPSED = round(time.time() - INIT_TIME)
        
        clock.tick(60)
        
        for event in pg.event.get():
            if event.type == pg.QUIT:
                run = False
                break
        
        keys = pg.key.get_pressed()
        
        if keys[pg.K_LEFT] and PLAYER.x - P_SPEED >= 0:
            PLAYER.x -= P_SPEED
            
        elif keys[pg.K_RIGHT] and PLAYER.x + P_SPEED + P_W <= W:
            PLAYER.x += P_SPEED
            
        draw(PLAYER, ELAPSED)
                   
    pg.quit()
    
    
if __name__ == '__main__':
    main()
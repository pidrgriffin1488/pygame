import pygame as pg

FPS = 60
WIDTH, HEIGHT = 1000, 600
WH = 150
HH = 200

# цвета выбраны с сайта: https://htmlcolorcodes.com/
LIGHT_BLUE = (0, 151, 255)
GREEN = (0 ,255, 64)
YELLOW = (255, 247, 0)
BLUE = (0, 68, 255)
BLUE_FAKE = (0, 170, 255)

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
screen.fill(LIGHT_BLUE)  # заливка фона
pg.display.set_caption("Игра")
clock = pg.time.Clock()

pg.draw.rect(screen, YELLOW, (WIDTH / 2 - WH / 2, HEIGHT / 2 - HH / 2, WH ,HH))
# 1:: x: WIDTH / 2 - WH / 2; y: HEIGHT / 2 - HH / 2
# 2:: x: WIDTH / 2 - WH / 2 + WH; y: HEIGHT / 2 - HH / 2
# 3:: x: (WIDTH / 2 - WH / 2 + WH + WIDTH / 2 - WH / 2)//2 ; y: HEIGHT / 2 - HH / 2 - 100
pg.draw.polygon(screen, BLUE, [
    [WIDTH / 2 - WH / 2, HEIGHT / 2 - HH / 2],
    [WIDTH / 2 - WH / 2 + WH ,  HEIGHT / 2 - HH / 2],
    [(WIDTH / 2 - WH / 2 + WH + WIDTH / 2 - WH / 2)//2 , HEIGHT / 2 - HH / 2 - 100]])
pg.draw.rect(screen, GREEN,[0, HEIGHT/2 - HH/2 +HH, WIDTH, HEIGHT-HEIGHT/2 - HH/2 +HH])
pg.draw.circle(screen,YELLOW, (WIDTH , 0), 100)

pg.display.update()

flag_play = True
while flag_play:
    clock.tick(FPS)

    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            flag_play = False
            break
    if not flag_play:
        break

    pg.display.update()

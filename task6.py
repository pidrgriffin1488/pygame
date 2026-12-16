import pygame as pg

FPS = 60
WIN_WIDTH, WIN_HEIGHT = 1000, 600
BALL_1_WIDHT = 50
BALL_1_HEIGHT = 50
BALL_2_WIDHT = 100
BALL_2_HEIGHT = 100
GREEN = (0, 255, 0)
WHITE = (255, 255, 255)
BROWN = (139, 69, 19)
GRAY = (128, 128, 128)
pg.init()
screen = pg.display.set_mode((WIN_WIDTH, WIN_HEIGHT))  # экран
pg.display.set_caption("Игра")
clock = pg.time.Clock()

background = pg.Surface((WIN_WIDTH, WIN_HEIGHT))
background.fill(BROWN)
pg.draw.rect(background, GRAY, (0 ,100, WIN_WIDTH,100))
pg.draw.rect(background, GRAY, (0 ,350, WIN_WIDTH,100))

ball_1 = pg.Surface((BALL_1_WIDHT, BALL_1_HEIGHT),pg.SRCALPHA)
rect_1 = ball_1.get_rect(centery=150)
rect_1.left = 0
pg.draw.circle(ball_1, (*GREEN, 100), (BALL_1_WIDHT / 2, BALL_1_HEIGHT / 2),25)
speed_1 = 5
ball_2 = pg.Surface((BALL_2_WIDHT, BALL_2_HEIGHT),pg.SRCALPHA)
rect_2 = ball_2.get_rect(centery=150)
rect_2.left = 0
pg.draw.circle(ball_2, (*WHITE, 50), (BALL_2_WIDHT / 2, BALL_2_HEIGHT / 2),40)
speed_2 = 4

screen.blit(background, (0, 0))
screen.blit(ball_1, rect_1)
screen.blit(ball_2, rect_2)
pg.display.update()  # обновляем окно, чтобы отобразить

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
    # отрисовка:

    rect_1.x += speed_1
    rect_2.x += speed_2
    if rect_1.left > WIN_WIDTH:
        speed_1 = -speed_1
        rect_1.centery = 400
    if rect_2.left > WIN_WIDTH:
        speed_2 = -speed_2
        rect_2.centery = 400
    if rect_1.right <= 0:
        speed_1 = -speed_1
        rect_1.centery = 150
    if rect_2.right <= 0:
        speed_2 = -speed_2
        rect_2.centery = 150

    screen.blit(background, (0, 0))
    screen.blit(ball_1, rect_1)
    screen.blit(ball_2, rect_2)
    pg.display.update()
#bimbimbambam

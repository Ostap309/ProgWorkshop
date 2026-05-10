import pygame as pg
import numpy as np
import sys

class Button:
    def __init__(self, color, x, y, width, height, text=''):
        self.color = color
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text

    def draw(self, win, outline=None):
        if outline:
            pg.draw.rect(win, outline, (self.x - 2, self.y - 2, self.width + 4, self.height + 4), 0)

        pg.draw.rect(win, self.color, (self.x, self.y, self.width, self.height), 0)

        if self.text != '':
            font = pg.font.SysFont('comicsans', 60)
            text = font.render(self.text, 1, (0, 0, 0))
            win.blit(text,
                     (self.x + (self.width / 2 - text.get_width() / 2),
                      self.y + (self.height / 2 - text.get_height() / 2)))

    def is_over(self, pos):
        if self.x < pos[0] < self.x + self.width and self.y < pos[1] < self.y + self.height:
            return True
        return False

WIDTH, HEIGHT = 800, 600

pg.init()
pg.display.set_caption('Фигуры')

clock = pg.time.Clock()

screen = pg.display.set_mode((WIDTH, HEIGHT), pg.RESIZABLE)

rect_x_shape, rect_y_shape = 250, 100
square_shape = 150
circle_radius = 80

surface = pg.Surface((200, 200))

rect_colour = [np.random.randint(255) for _ in range(3)]
square_colour = [np.random.randint(255) for _ in range(3)]
circle_colour = [np.random.randint(255) for _ in range(3)]
triangle_colour = [np.random.randint(255) for _ in range(3)]

rect_x_sp = 0.25
rect_x = 50

square_x_sp = 0.35
square_x = 50

circle_x_sp = 0.3
circle_x = 100

tr_x_sp = 0.5
tr_x1, tr_x2, tr_x3 = 100, 200, 300
tr_y1, tr_y2, tr_y3 = 580, 420, 580

check = 8
button = Button((100, 200, 250), WIDTH - 320, 50, 300, 100, 'off sound')
sound = True

pg.mixer.music.load('../AB.mp3')
pg.mixer.music.play(-1)

while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()

        if event.type == pg.MOUSEBUTTONDOWN:
            x, y = event.pos
            if rect_x <= x <= rect_x + rect_x_shape and 10 <= y <= 10 + rect_y_shape:
                rect_colour = [np.random.randint(255) for _ in range(3)]

            if square_x <= x <= square_x + square_shape and 110 <= y <= 110 + square_shape:
                square_colour = [np.random.randint(255) for _ in range(3)]

            if np.sqrt((x - circle_x)**2 + (y - 340)**2) <= circle_radius:
                circle_colour = [np.random.randint(255) for _ in range(3)]

            if np.sign((tr_x1 - x) * (tr_y2 - tr_y1) - (tr_x2 - tr_x1) * (tr_y1 - y)) == np.sign(
                    (tr_x2 - x) * (tr_y3 - tr_y2) - (tr_x3 - tr_x2) * (tr_y2 - y)) == np.sign(
                    (tr_x3 - x) * (tr_y1 - tr_y3) - (tr_x1 - tr_x3) * (tr_y3 - y)):
                triangle_colour = [np.random.randint(255) for _ in range(3)]

            if button.is_over(event.pos):
                button.text = 'on sound' if button.text == 'off sound' else 'off sound'
                sound = not sound

                if sound:
                    pg.mixer.music.unpause()
                else:
                    pg.mixer.music.pause()

    if rect_x + rect_x_shape >= WIDTH or rect_x <= 0:
        if np.sign(rect_x_sp) > 0:
            rect_x -= 2
        else:
            rect_x += 2
        rect_x_sp *= -1
        rect_colour = [np.random.randint(255) for _ in range(3)]

    if square_x + square_shape >= WIDTH or square_x <= 0:
        if np.sign(square_x_sp) > 0:
            square_x -= 2
        else:
            square_x += 2
        square_x_sp *= -1
        square_colour = [np.random.randint(255) for _ in range(3)]

    if circle_x + circle_radius >= WIDTH or circle_x - circle_radius <= 0:
        if np.sign(circle_x_sp) > 0:
            circle_x -= 2
        else:
            circle_x += 2
        circle_x_sp *= -1
        circle_colour = [np.random.randint(255) for _ in range(3)]

    if tr_x3 >= WIDTH or tr_x1 <= 0:
        if np.sign(tr_x_sp) > 0:
            tr_x1 -= 2
            tr_x2 -= 2
            tr_x3 -= 2
        else:
            tr_x1 += 2
            tr_x2 += 2
            tr_x3 += 2
        tr_x_sp *= -1
        tr_colour = [np.random.randint(255) for _ in range(3)]

    screen.fill((255, 255, 255))
    button.draw(screen)
    pg.draw.rect(screen, rect_colour, (rect_x, 10, rect_x_shape, rect_y_shape))
    pg.draw.rect(screen, square_colour, (square_x, 110, square_shape, square_shape))
    pg.draw.circle(screen, circle_colour, center=(circle_x, 340), radius=circle_radius)
    pg.draw.polygon(screen, triangle_colour, ((tr_x1, tr_y1), (tr_x2, tr_y2), (tr_x3, tr_y3)))

    dt = clock.tick(144)
    rect_x += rect_x_sp * dt
    square_x += square_x_sp * dt
    circle_x += circle_x_sp * dt

    tr_x1 += tr_x_sp * dt
    tr_x2 += tr_x_sp * dt
    tr_x3 += tr_x_sp * dt

    pg.display.update()

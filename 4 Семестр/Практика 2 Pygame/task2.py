import pygame as pg
import numpy as np
import random

pg.init()

WIDTH, HEIGHT = 800, 600
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("Чеботарев Остап Русланович")


class MovingFigure:
    def __init__(self, x, y, width, height, figure_type):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.figure_type = figure_type
        self.color = self.get_random_color()
        self.speed = random.choice([random.randint(-4, -2), random.randint(2, 4)])
        self.rect = pg.Rect(x, y, width, height)

    # Возвращает случайный RGB кортеж
    def get_random_color(self):
        return (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))

    # Обновляет позицию объекта в пространстве и проверяет коллизию с границей окна
    def update(self):
        self.x += self.speed

        # Проверка столкновения с границами окна
        if self.x < 0 or self.x + self.width > WIDTH:
            self.speed *= -1
            self.color = self.get_random_color()

        # Обновление координат хитбокса
        self.rect.x = self.x
        self.rect.y = self.y

    # Отрисовка фигуры на экране
    def draw(self, screen):
        if self.figure_type == 'square':
            pg.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
        elif self.figure_type == 'rectangle':
            pg.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
        elif self.figure_type == 'circle':
            radius = self.width // 2
            pg.draw.circle(screen, self.color, (self.x + radius, self.y + radius), radius)
        elif self.figure_type == 'triangle':
            points = [
                (self.x + self.width // 2, self.y),
                (self.x, self.y + self.height),
                (self.x + self.width, self.y + self.height)
            ]
            pg.draw.polygon(screen, self.color, points)

    # Проверка на нажатие
    def is_clicked(self, pos):
        radius = self.width // 2
        center_x, center_y = (self.x + radius, self.y + radius)
        if self.figure_type == "circle" and np.sqrt(
                (pos[0] - center_x) ** 2 + (pos[1] - center_y) ** 2) <= self.width // 2:
            return True

        if self.figure_type == "triangle":
            tr_p1, tr_p2, tr_p3 = (
                (self.x + self.width // 2, self.y),
                (self.x, self.y + self.height),
                (self.x + self.width, self.y + self.height)
            )

            tr_x1, tr_y1 = tr_p1
            tr_x2, tr_y2 = tr_p2
            tr_x3, tr_y3 = tr_p3
            x = pos[0]
            y = pos[1]

            if np.sign((tr_x1 - x) * (tr_y2 - tr_y1) - (tr_x2 - tr_x1) * (tr_y1 - y)) == np.sign(
                    (tr_x2 - x) * (tr_y3 - tr_y2) - (tr_x3 - tr_x2) * (tr_y2 - y)) == np.sign(
                (tr_x3 - x) * (tr_y1 - tr_y3) - (tr_x1 - tr_x3) * (tr_y3 - y)):
                return True

        if self.figure_type in ("rectangle", "square"):
            return self.rect.collidepoint(pos)

        return False


figures = [
    MovingFigure(50, 100, 80, 80, "square"),
    MovingFigure(50, 200, 120, 60, "rectangle"),
    MovingFigure(50, 300, 80, 80, "circle"),
    MovingFigure(50, 400, 80, 80, "triangle")
]

clock = pg.time.Clock()
running = True

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        elif event.type == pg.MOUSEBUTTONDOWN:
            for figure in figures:
                if figure.is_clicked(event.pos):
                    figure.color = figure.get_random_color()

    for figure in figures:
        figure.update()

    screen.fill((0, 0, 0))

    for figure in figures:
        figure.draw(screen)

    pg.display.flip()
    clock.tick(60)

pg.quit()

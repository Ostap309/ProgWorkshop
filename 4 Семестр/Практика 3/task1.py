import pygame as pg
import time
import random

pg.init()

window_width = 800
window_height = 600
background = "fon.png"

window = pg.display.set_mode((window_width, window_height))
pg.display.set_caption("Чеботарев Остап Русланович [Игра v1.0]")

speed_x = 0
speed_y = 0
background_shift = 0
sprite_speed = 5

img1 = pg.image.load(background)
back_fon = pg.transform.scale(img1, (window_width, window_height))


class Player(pg.sprite.Sprite):
    def __init__(self, filename, x=100, y=250):
        pg.sprite.Sprite.__init__(self)
        self.image = pg.image.load(filename)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def update(self, speed_x, speed_y):
        self.rect.x += speed_x
        self.rect.y += speed_y

        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > window_width:
            self.rect.right = window_width
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > window_height:
            self.rect.bottom = window_height


class Enemy(pg.sprite.Sprite):
    def __init__(self, filename, x, y):
        pg.sprite.Sprite.__init__(self)
        self.image = pg.image.load(filename)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed_x = random.choice([-2, -1, 1, 2])
        self.speed_y = random.choice([-2, -1, 1, 2])

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        # Отскок от границ
        if self.rect.left <= 0 or self.rect.right >= window_width:
            self.speed_x *= -1
        if self.rect.top <= 0 or self.rect.bottom >= window_height:
            self.speed_y *= -1


class Arrow(pg.sprite.Sprite):
    def __init__(self, x, y, filename):
        pg.sprite.Sprite.__init__(self)
        self.image = pg.image.load(filename)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = 10

    def update(self):
        self.rect.x += self.speed
        # Удаляем стрелу, если она вышла за экран
        if self.rect.left > window_width:
            self.kill()


# Создание объектов
filename = "valorant.png"
arrow_img = "arrow.png"
hero = Player(filename)

# Два дополнительных спрайта (враги)
enemy1 = Enemy("skelet.png", 300, 100)
enemy2 = Enemy("tikva.png", 500, 400)

# Группа спрайтов
all_sprites = pg.sprite.Group()
all_sprites.add(hero)
all_sprites.add(enemy1)
all_sprites.add(enemy2)

# Отдельная группа для врагов (для проверки коллизий)
enemies = pg.sprite.Group()
enemies.add(enemy1)
enemies.add(enemy2)

# Группа для стрел
arrows = pg.sprite.Group()

running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

        # Обработка нажатия клавиш
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_a:
                speed_x = -sprite_speed
            elif event.key == pg.K_d:
                speed_x = sprite_speed
            elif event.key == pg.K_w:
                speed_y = -sprite_speed
            elif event.key == pg.K_s:
                speed_y = sprite_speed
            # Выстрел стрелой при нажатии пробела
            elif event.key == pg.K_SPACE:
                # Стрела создаётся у правого края спрайта героя
                arrow = Arrow(hero.rect.right, hero.rect.centery, arrow_img)
                all_sprites.add(arrow)
                arrows.add(arrow)

        # Обработка отпускания клавиш
        if event.type == pg.KEYUP:
            if event.key in (pg.K_a, pg.K_d):
                speed_x = 0
            elif event.key in (pg.K_w, pg.K_s):
                speed_y = 0

    # Обновление позиций
    hero.update(speed_x, speed_y)
    enemies.update()
    arrows.update()

    # Проверка коллизий: стрелы и враги
    collisions = pg.sprite.groupcollide(arrows, enemies, True, True)
    if collisions:
        pass

    # Движение фона при достижении спрайтом границ слева/справа
    if hero.rect.left <= 0 and speed_x < 0:
        background_shift = (background_shift - speed_x) % window_width
    elif hero.rect.right >= window_width and speed_x > 0:
        background_shift = (background_shift - speed_x) % window_width

    # Отрисовка
    window.blit(back_fon, (background_shift, 0))
    if background_shift != 0:
        window.blit(back_fon, (background_shift - window_width, 0))

    all_sprites.draw(window)

    pg.display.update()
    time.sleep(0.02)

pg.quit()

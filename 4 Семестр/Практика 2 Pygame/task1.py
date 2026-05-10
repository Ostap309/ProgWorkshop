import pygame
from random import randint

pygame.init()

# Настройка дисплея
screen = pygame.display.set_mode((800, 600), pygame.RESIZABLE)
pygame.display.set_caption("Чеботарев Остап Русланович")

random_rects = []
random_colors = []
for _ in range(5):
    random_rects.append((randint(0, 800), randint(0, 600), randint(0, 300), randint(0, 300)))
    random_colors.append((randint(0, 255), randint(0, 255), randint(0, 255)))

points = [(400, 100), (300, 350), (550, 200), (250, 200), (500, 350)]
lines_to_draw = [(1, 0), (0, 4), (4, 3), (3, 2), (2, 1)]

image = pygame.image.load('apple.png').convert_alpha()
image_rect = image.get_rect()

page = 0

# Цикл работы программы
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                page += 1

    screen.fill("white")

    match page:
        case 0:
            pygame.draw.circle(screen, "red", (100, 100), 100)
        case 1:
            pygame.draw.circle(screen, "green", (100, 300), 60, 15)
        case 2:
            pygame.draw.circle(screen, "blue", (screen.get_width() / 2, screen.get_height() / 2), 100)
        case 3:
            pygame.draw.rect(screen, "red", (500, 400, 300, 200))
        case 4:
            for i in range(5):
                pygame.draw.rect(screen, random_colors[i], random_rects[i])
        case 5:
            CENTER = (screen.get_width() / 2, screen.get_height() / 2)
            pygame.draw.rect(screen, "brown", (CENTER[0] - 100, CENTER[1] + 150, 200, 200), width=2)
            pygame.draw.polygon(screen, "red", [(CENTER[0] - 120, CENTER[1] + 150),
                                                (CENTER[0] + 120, CENTER[1] + 150), CENTER], width=2)
            pygame.draw.rect(screen, "black", (CENTER[0] + 10, CENTER[1] + 200, 60, 150), width=2)
            pygame.draw.rect(screen, "black", (CENTER[0] - 80, CENTER[1] + 180, 50, 70), width=2)
        case 6:
            for start_idx, end_idx in lines_to_draw:
                pygame.draw.line(screen, "red", points[start_idx], points[end_idx], width=4)
        case 7:
            screen.blit(image, image_rect)
        case 8:
            image_rect.center = (screen.get_width() / 2, screen.get_height() / 2)
            screen.blit(image, image_rect)


    # Обновление изображения
    pygame.display.flip()

pygame.quit()

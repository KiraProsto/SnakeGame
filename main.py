import settings
import pygame
from random import randint

# загрузка рекорда
try:
    with open("record.txt", "r") as file:
        max_count = int(file.read())
except:
    max_count = 0


# создание игры
pygame.init()
screen = pygame.display.set_mode(settings.screen_size)
clock = pygame.time.Clock()

# шапка игры
header = pygame.rect.Rect(0, 0, settings.width, settings.header_heigth)
font = pygame.font.Font(None, 36)

# переменные
snake = [pygame.rect.Rect(0, settings.header_heigth, 25, 25)]

fruit_image = pygame.image.load("apple.png")
fruit_image = pygame.transform.scale(fruit_image, (28, 28))
fruit = fruit_image.get_rect()
fruit = pygame.rect.Rect(
    randint(25, settings.width - 25),
    randint(settings.header_heigth + 25, settings.heigth - 25),
    25,
    25,
)

count = 0
direction_x = 1
direction_y = 0
last_move_time = pygame.time.get_ticks()
next_direction = (direction_x, direction_y)


# проигрыш
def game_over():
    overlay = pygame.Surface((settings.width, settings.heigth), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 180))

    # кнопки
    restart_btn = pygame.Rect(settings.width // 2 - 100, 350, 200, 50)
    exit_btn = pygame.Rect(settings.width // 2 - 100, 420, 200, 50)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if restart_btn.collidepoint(event.pos):
                    with open("record.txt", "w") as file:
                        file.write(str(max_count))
                    return "restart"
                if exit_btn.collidepoint(event.pos):
                    with open("record.txt", "w") as file:
                        file.write(str(max_count))
                    pygame.quit()
                    quit()

        screen.blit(overlay, (0, settings.header_heigth))
        # текст
        text_game_over = font.render("GAME OVER, AXAXXAXXA", True, (255, 0, 0))
        screen.blit(
            text_game_over, (settings.width // 2 - text_game_over.get_width() // 2, 250)
        )
        # кнопки
        pygame.draw.rect(screen, (200, 200, 200), restart_btn)
        pygame.draw.rect(screen, (200, 200, 200), exit_btn)
        # текст на кнопках
        restart_text = font.render("Restart", True, (0, 0, 0))
        exit_text = font.render("Exit", True, (0, 0, 0))

        screen.blit(restart_text, (restart_btn.x + 50, restart_btn.y + 13))
        screen.blit(exit_text, (exit_btn.x + 70, exit_btn.y + 13))

        pygame.display.update()


# === ИГРА ===
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

    # фон
    screen.fill(settings.background_color)
    for row in range(settings.rows + settings.header_heigth):
        for col in range(settings.cols):
            if (row + col) % 2 == 0:
                color = settings.cell_light
            else:
                color = settings.cell_dark

            pygame.draw.rect(
                screen,
                color,
                (
                    col * settings.cell,
                    row * settings.cell,
                    settings.cell,
                    settings.cell,
                ),
            )

    # шапка
    pygame.draw.rect(screen, settings.header_color, header)
    text_point = font.render(f"Point: {count}", True, (255, 255, 255))
    screen.blit(text_point, (20, 15))
    text_max_point = font.render(f"Max point: {max_count}", True, (255, 255, 255))
    screen.blit(text_max_point, (350, 15))

    # персонажи
    for segment in snake:
        pygame.draw.rect(screen, settings.snake_color, segment)
    screen.blit(
        fruit_image,
        fruit,
    )

    # направление
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and direction_y != 1:
        next_direction = (0, -1)
    elif keys[pygame.K_s] and direction_y != -1:
        next_direction = (0, 1)
    elif keys[pygame.K_a] and direction_x != 1:
        next_direction = (-1, 0)
    elif keys[pygame.K_d] and direction_x != -1:
        next_direction = (1, 0)

    # движение змеи
    current_time = pygame.time.get_ticks()
    if current_time - last_move_time >= settings.speed:
        last_move_time = current_time
        direction_x, direction_y = next_direction

        new_head = snake[0].copy()
        new_head.x += direction_x * settings.cell
        new_head.y += direction_y * settings.cell
        snake.insert(0, new_head)

        # выход за границы поля
        if new_head.left > settings.width:
            new_head.right = 0
        if new_head.right < 0:
            new_head.left = settings.width
        if new_head.top > settings.heigth:
            new_head.top = settings.header_heigth
        if new_head.top < settings.header_heigth:
            new_head.top = settings.heigth

        # фрукты
        if not new_head.colliderect(fruit):
            snake.pop()
        else:
            fruit.x = randint(0, settings.cols - 1) * settings.cell
            fruit.y = (
                randint(0, settings.rows - 1) * settings.cell + settings.header_heigth
            )
            count += 1

    # столкновение с собой
    for segment in snake[1:]:
        if new_head.colliderect(segment):
            result = game_over()
            if result == "restart":
                snake = [pygame.rect.Rect(0, settings.header_heigth, 25, 25)]
                direction_x = 1
                direction_y = 0
                count = 0
                fruit = pygame.rect.Rect(
                    randint(25, settings.width - 25),
                    randint(settings.header_heigth + 25, settings.heigth - 25),
                    25,
                    25,
                )

    # проверка рекорда
    if count > max_count:
        max_count = count

    # обновление
    clock.tick(settings.FPS)
    pygame.display.update()

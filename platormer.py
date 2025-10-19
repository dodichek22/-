import pygame
import sys

# Инициализация Pygame
pygame.init()

# Установка размеров окна и фоновой картинки
screen_width = 800
screen_height = 600

screen = pygame.display.set_mode((screen_width, screen_height))
bg = pygame.transform.scale(pygame.image.load('jungle.jpg'), (1100,900))
bg_width, bg_height = bg.get_size()

# Установка заголовка окна
pygame.display.set_caption("Платформер")
# Загрузка музыки
pygame.mixer.music.load('Standoff 2, каждый день.mp3')
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.1)

jump_sound = pygame.mixer.Sound('jump.mp3')

y_speed = 0
gravity = 0.5
jump_strength = -10
on_ground = True

platforms = [(0, bg_height, bg_width, 10),
             (600, 700, 100, 10),
             (700, 800, 100, 10),
             (400, 700, 100, 10),
             (300, 600, 100, 10),
             (200, 500, 100, 10),
             (400, 400, 150, 10),
             (220, 300, 70, 10),
             (370, 200, 100, 10),
             (490, 100, 100, 10)]

player = pygame.transform.scale(pygame.image.load('monkey.png'), (70,70))
player_rect = player.get_rect()
player_rect.x = 100
player_rect.y = 150

pizza = pygame.transform.scale(pygame.image.load('banana.png'), (70,70))
pizza_rect = pizza.get_rect()
pizza_rect.x = 530
pizza_rect.y = 30

win = pygame.font.SysFont('Arial', 50).render("ez banana", True, (0,255,0))

# Определение камеры
camera = pygame.Rect(0, 0, screen_width, screen_height)

# Основной цикл игры

running = True
finish = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not finish:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LCTRL]:
            player_rect.x -= 3
        if keys[pygame.K_LALT]:
            player_rect.x += 3
        if keys[pygame.K_F4] and on_ground:
            y_speed = jump_strength
            jump_sound.play()

        y_speed += gravity
        player_rect.y += y_speed

        if y_speed != 0:
            on_ground = False

        # Обновление позиции камеры
        camera.x = player_rect.x - screen_width // 2
        camera.y = player_rect.y - screen_height // 2

# Ограничение камеры границами фона

        camera.x = max(0, min(camera.x, bg_width - screen_width))
        camera.y = max(0, min(camera.y, bg_height - screen_height))

        screen.blit(bg, (-camera.x, -camera.y))
        screen.blit(player, (player_rect.x - camera.x, player_rect.y - camera.y))
        screen.blit(pizza, (pizza_rect.x - camera.x, pizza_rect.y - camera.y))

        # Проверка столкновений с платформами

        for platform in platforms:
            platform_rect = pygame.Rect(platform)
            if player_rect.colliderect(platform_rect) and y_speed > 0:
                player_rect.y = platform_rect.top - player_rect.height
                y_speed = 0
                on_ground = True

        if player_rect.colliderect(pizza_rect):
            screen.blit(win, (300, 300))
            finish = True

        # Рисование платформ

        for platform in platforms:
            pygame.draw.rect(screen, (0, 100, 200), (platform[0] - camera.x, platform[1] - camera.y, platform[2], platform[3]))

        # Обновление экрана
    pygame.display.flip()
    pygame.time.delay(20)
pygame.quit()
sys.exit()


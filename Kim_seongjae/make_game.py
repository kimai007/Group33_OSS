import pygame
import random

def mk_game(height, width, mask):
    pygame.init()

    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Pacman Map made by you")

    pygame.font.init()
    font = pygame.font.SysFont(None, 30)

    running = True

    radius = 6
    px, py = mk_pacman_location(mask, radius)
    speed = 3
    direction = 'r'

    enemy_size = 12
    enemy_speed = 2

    enemy_colors = [(255, 0, 0), (255, 165, 0), (255, 255, 0), (0, 255, 0)]

    enemy_directions = ['u', 'r', 'd', 'l']
    enemies = []

    for color, enemy_direction in zip(enemy_colors, enemy_directions):
        x, y = mk_enemy_location(mask, enemy_size)
        enemies.append([x, y, color, enemy_direction])

    food_radius = 3
    foods = []

    while len(foods) < 30:
        x, y = mk_food(mask, food_radius)

        if [x, y] not in foods:
            foods.append([x, y])

    score = 0
    start_time = pygame.time.get_ticks()
    game_time = 120

    while running == True:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()

        if keys[pygame.K_UP]:
            direction = 'u'
            nextY = py - speed
            if mk_wall(mask, px, nextY, radius) == False:
                py = nextY

        if keys[pygame.K_DOWN]:
            direction = 'd'
            nextY = py + speed
            if mk_wall(mask, px, nextY, radius) == False:
                py = nextY

        if keys[pygame.K_LEFT]:
            direction = 'l'
            nextX = px - speed
            if mk_wall(mask, nextX, py, radius) == False:
                px = nextX

        if keys[pygame.K_RIGHT]:
            direction = 'r'
            nextX = px + speed
            if mk_wall(mask, nextX, py, radius) == False:
                px = nextX

        for enemy in enemies:
            mk_enemy_move(mask, enemy, enemy_speed, enemy_size)

            if mk_defeat(px, py, radius, enemy):
                running = False
                break

        if running == False:
            break

        for food in foods[:]:
            dx = px - food[0]
            dy = py - food[1]

            if dx * dx + dy * dy <= (radius + food_radius) ** 2:
                foods.remove(food)
                score += 1

        elapsed_time = (pygame.time.get_ticks() - start_time) // 1000
        remaining_time = max(0, game_time - elapsed_time)

        screen.fill((0, 0, 0))

        for y in range(height):
            for x in range(width):
                if mask[y, x] == 255:
                    pygame.draw.rect(screen, (0, 0, 255), (x, y, 1, 1))

        for food in foods:
            pygame.draw.circle(screen, (255, 255, 255), food, food_radius)

        match direction:
            case 'u':
                mk_pacmanU(screen, px, py, radius)
            case 'd':
                mk_pacmanD(screen, px, py, radius)
            case 'l':
                mk_pacmanL(screen, px, py, radius)
            case 'r':
                mk_pacmanR(screen, px, py, radius)

        for enemy in enemies:
            mk_enemy(screen, enemy[0], enemy[1], enemy_size, enemy[2])

        score_text = font.render(f"SCORE: {score}", True, (255, 255, 255))
        timer_text = font.render(
            f"TIME: {remaining_time // 60:02}:{remaining_time % 60:02}",
            True,
            (255, 255, 255)
        )

        screen.blit(score_text, (10, 10))
        screen.blit(timer_text, (width - timer_text.get_width() - 10, 10))

        pygame.display.flip()

        if remaining_time <= 0:
            if score >= 20:
                grade = 'S'
            elif score >= 10:
                grade = 'A'
            elif score >= 5:
                grade = 'B'
            else:
                grade = 'C'

            screen.fill((0, 0, 0))

            win_text = font.render("YOU WIN!", True, (255, 255, 0))
            score_result = font.render(f"FINAL SCORE: {score}", True, (255, 255, 255))
            grade_result = font.render(f"GRADE: {grade}", True, (255, 255, 255))

            screen.blit(win_text, (width // 2 - win_text.get_width() // 2, height // 2 - 50))
            screen.blit(score_result, (width // 2 - score_result.get_width() // 2, height // 2))
            screen.blit(grade_result, (width // 2 - grade_result.get_width() // 2, height // 2 + 40))

            pygame.display.flip()
            pygame.time.delay(3000)

            running = False

    pygame.quit()


def mk_pacmanR(screen, px, py, radius):
    pygame.draw.circle(screen, (255, 255, 0), (px, py), radius)

    mouth = [
        (px, py),
        (px + radius, py - radius // 2),
        (px + radius, py + radius // 2)
    ]

    pygame.draw.polygon(screen, (0, 0, 0), mouth)


def mk_pacmanL(screen, px, py, radius):
    pygame.draw.circle(screen, (255, 255, 0), (px, py), radius)

    mouth = [
        (px, py),
        (px - radius, py - radius // 2),
        (px - radius, py + radius // 2)
    ]

    pygame.draw.polygon(screen, (0, 0, 0), mouth)


def mk_pacmanU(screen, px, py, radius):
    pygame.draw.circle(screen, (255, 255, 0), (px, py), radius)

    mouth = [
        (px, py),
        (px - radius // 2, py - radius),
        (px + radius // 2, py - radius)
    ]

    pygame.draw.polygon(screen, (0, 0, 0), mouth)


def mk_pacmanD(screen, px, py, radius):
    pygame.draw.circle(screen, (255, 255, 0), (px, py), radius)

    mouth = [
        (px, py),
        (px - radius // 2, py + radius),
        (px + radius // 2, py + radius)
    ]

    pygame.draw.polygon(screen, (0, 0, 0), mouth)


def mk_pacman_location(mask, radius):
    height, width = mask.shape

    while True:
        x = random.randint(radius, width - radius - 1)
        y = random.randint(radius, height - radius - 1)

        if not mk_wall(mask, x, y, radius):
            return x, y


def mk_wall(mask, x, y, radius):
    height, width = mask.shape

    for dy in range(-radius, radius + 1):
        for dx in range(-radius, radius + 1):
            if dx * dx + dy * dy <= radius * radius:

                px = x + dx
                py = y + dy

                if px < 0 or px >= width or py < 0 or py >= height:
                    return True

                if mask[py, px] == 255:
                    return True

    return False


def mk_enemy(screen, x, y, size, color):
    pygame.draw.rect(screen, color, (x, y, size, size))

    eye_y = y + size // 3
    left_eye_x = x + size // 4
    right_eye_x = x + size * 3 // 4

    pygame.draw.circle(screen, (255, 255, 255), (left_eye_x, eye_y), size // 6)
    pygame.draw.circle(screen, (255, 255, 255), (right_eye_x, eye_y), size // 6)

    pygame.draw.circle(screen, (0, 0, 0), (left_eye_x, eye_y), size // 12)
    pygame.draw.circle(screen, (0, 0, 0), (right_eye_x, eye_y), size // 12)


def mk_enemy_location(mask, size):
    height, width = mask.shape

    while True:
        x = random.randint(0, width - size)
        y = random.randint(0, height - size)

        if not mk_wall(mask, x + size // 2, y + size // 2, size):
            return x, y


def mk_turn_right(direction):
    directions = {
        'u': 'r',
        'r': 'd',
        'd': 'l',
        'l': 'u'
    }

    return directions[direction]


def mk_enemy_move(mask, enemy, speed, size):
    x, y, color, direction = enemy

    if direction == 'u':
        nextX, nextY = x, y - speed
    elif direction == 'd':
        nextX, nextY = x, y + speed
    elif direction == 'l':
        nextX, nextY = x - speed, y
    else:
        nextX, nextY = x + speed, y

    if mk_wall(mask, nextX + size // 2, nextY + size // 2, size):
        direction = mk_turn_right(direction)

        if direction == 'u':
            nextX, nextY = x, y - speed
        elif direction == 'd':
            nextX, nextY = x, y + speed
        elif direction == 'l':
            nextX, nextY = x - speed, y
        else:
            nextX, nextY = x + speed, y

    if not mk_wall(mask, nextX + size // 2, nextY + size // 2, size):
        enemy[0] = nextX
        enemy[1] = nextY

    enemy[3] = direction


def mk_defeat(px, py, radius, enemy):
    enemy_rect = pygame.Rect(enemy[0], enemy[1], 12, 12)

    pacman_rect = pygame.Rect(
        px - radius,
        py - radius,
        radius * 2,
        radius * 2
    )

    return pacman_rect.colliderect(enemy_rect)


def mk_food(mask, radius):
    height, width = mask.shape

    while True:
        x = random.randint(radius, width - radius - 1)
        y = random.randint(radius, height - radius - 1)

        if mk_wall(mask, x, y, radius) == False:
            return x, y

import pygame
import numpy as np

pygame.init()
pygame.mixer.init(frequency=44100, size=-16, channels=1)

WIDTH, HEIGHT = 700, 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Виртуальное пианино")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (180, 180, 180)
BLUE = (100, 180, 255)

notes = {
    "A": 261.63,
    "W": 277.18,
    "S": 293.66,
    "E": 311.13,
    "D": 329.63,
    "F": 349.23,
    "T": 369.99,
    "G": 392.00,
    "Y": 415.30,
    "H": 440.00,
    "U": 466.16,
    "J": 493.88
}

def play_note(freq):
    sample_rate = 44100
    duration = 0.4
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    wave = np.sin(2 * np.pi * freq * t)
    sound = (wave * 12000).astype(np.int16)
    pygame.mixer.Sound(sound).play()

white_keys = ["A", "S", "D", "F", "G", "H", "J"]
black_keys = ["W", "E", "T", "Y", "U"]

running = True

while running:
    screen.fill(GRAY)

    key_width = WIDTH // 7

    for i, key in enumerate(white_keys):
        rect = pygame.Rect(i * key_width, 0, key_width, HEIGHT)
        pygame.draw.rect(screen, WHITE, rect)
        pygame.draw.rect(screen, BLACK, rect, 2)

        font = pygame.font.SysFont(None, 30)
        text = font.render(key, True, BLACK)
        screen.blit(text, (i * key_width + 45, 240))

    black_positions = [0.7, 1.7, 3.7, 4.7, 5.7]

    for i, key in enumerate(black_keys):
        x = int(black_positions[i] * key_width)
        rect = pygame.Rect(x, 0, int(key_width * 0.6), 170)
        pygame.draw.rect(screen, BLACK, rect)

        text = font.render(key, True, WHITE)
        screen.blit(text, (x + 20, 130))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            key = pygame.key.name(event.key).upper()
            if key in notes:
                play_note(notes[key])

        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos

            clicked_black = False

            for i, key in enumerate(black_keys):
                bx = int(black_positions[i] * key_width)
                if bx <= x <= bx + int(key_width * 0.6) and y <= 170:
                    play_note(notes[key])
                    clicked_black = True
                    break

            if not clicked_black and y <= HEIGHT:
                index = min(x // key_width, 6)
                play_note(notes[white_keys[index]])

    pygame.display.flip()

pygame.quit()

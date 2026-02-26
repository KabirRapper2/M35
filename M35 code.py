import pygame
from pygame.locals import *
import random

pygame.init()
clock = pygame.time.Clock()
fps = 200

screen_width = 864
screen_height = 936
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Flappy Bird')

ground_scroll = 0
scroll_speed = 4
gravity = 0.5
bird_velocity = 0
ground_y = 768

game_over = False
score = 0
font = pygame.font.SysFont('Bauhaus 93', 60)

bg = pygame.image.load("bg.png")
bg = pygame.transform.scale(bg, (screen_width, screen_height))
ground_img = pygame.image.load("ground.png")
pipe_img = pygame.image.load("pipe.png").convert_alpha()

bird_frames = []
for num in range(1, 4):
    bird_frames.append(pygame.image.load(f"bird{num}.png").convert_alpha())
bird_frame_index = 0
animation_counter = 0

bird_rect = bird_frames[0].get_rect(center=(100, int(screen_height / 2)))

pipe_pairs = {}
pipe_gap = 300
pipe_frequency = 4000
last_pipe = pygame.time.get_ticks() - pipe_frequency

run = True
while run:
    clock.tick(fps)

    screen.blit(bg, (0, 0))

    if not game_over:
        bird_velocity += gravity
        bird_velocity = min(bird_velocity, 8)
        bird_rect.y += int(bird_velocity)

        animation_counter += 1
        if animation_counter > 10:
            animation_counter = 0
            bird_frame_index = (bird_frame_index + 1) % len(bird_frames)

        rotated_bird = pygame.transform.rotate(bird_frames[bird_frame_index], -bird_velocity * 2)
        screen.blit(rotated_bird, bird_rect)

        time_now = pygame.time.get_ticks()
        if time_now - last_pipe > pipe_frequency:
            pipe_height = random.randint(200, 400)
            btm_pipe = pipe_img.get_rect(midtop=(screen_width, pipe_height + pipe_gap // 2))
            top_pipe = pipe_img.get_rect(midbottom=(screen_width, pipe_height - pipe_gap // 2))
            pipe_pairs[time_now] = (btm_pipe, top_pipe, False)
            last_pipe = time_now

        for spawn_time in list(pipe_pairs.keys()):
            btm_pipe, top_pipe, scored = pipe_pairs[spawn_time]

            btm_pipe.x -= scroll_speed
            top_pipe.x -= scroll_speed

            screen.blit(pipe_img, btm_pipe)
            flipped_pipe = pygame.transform.flip(pipe_img, False, True)
            screen.blit(flipped_pipe, top_pipe)

            if not scored and btm_pipe.right < bird_rect.left:
                score += 1
                pipe_pairs[spawn_time] = (btm_pipe, top_pipe, True)

            if btm_pipe.right < 0:
                del pipe_pairs[spawn_time]

        if bird_rect.bottom >= ground_y or bird_rect.top <= 0:
            game_over = True

        for spawn_time in pipe_pairs:
            btm_pipe, top_pipe, _ = pipe_pairs[spawn_time]
            if bird_rect.colliderect(btm_pipe) or bird_rect.colliderect(top_pipe):
                game_over = True
    else:
        over_text = font.render('Game Over', True, (255, 255, 255))
        screen.blit(over_text, (screen_width // 2 - over_text.get_width() // 2, screen_height // 3))
        restart_text = font.render('Click to Restart', True, (255, 255, 255))
        screen.blit(restart_text, (screen_width // 2 - restart_text.get_width() // 2, screen_height // 2))

    for i in range(0, 10):
        screen.blit(ground_img, (ground_scroll + i * 48, ground_y))
    ground_scroll -= scroll_speed
    if abs(ground_scroll) > 35:
        ground_scroll = 0

    score_text = font.render(f'Score: {int(score)}', True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    for event in pygame.event.get():
        if event.type == QUIT:
            run = False
        if event.type == MOUSEBUTTONDOWN:
            if not game_over:
                bird_velocity = -10
            else:
                game_over = False
                pipe_pairs.clear()
                bird_rect.center = (100, int(screen_height / 2))
                score = 0
                bird_velocity = 0

    pygame.display.update()

pygame.quit()
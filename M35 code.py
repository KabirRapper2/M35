import pygame

pygame.init()
clock = pygame.time.Clock()
fps = 240
screen_width = 864
screen_height = 936
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Flappy Bird")

bg = pygame.image.load("bg.png")
ground = pygame.image.load("ground.png")

ground_scroll = 0
scroll_spped = 4
gravity = 0.5
bird_velocity = 0
ground_y = 768

bird_frames = []
for num in range(1, 4):
    bird_frames.append(pygame.image.load(f"bird{num}.png").convert_alpha())

bird_frame_index = 0
animation_counter = 0

bird_rect = bird_frames[0].get_rect(center=(100, (screen_height / 2)))

# Game Variables
running = True
while running:
    clock.tick(fps)
    screen.blit(bg, (0, 0))
    screen.blit(ground, (0, screen_height - 100))

    bird_velocity += gravity
    bird_velocity = min(bird_velocity, 2)
    bird_rect.y += int(bird_velocity)
    ground_scroll -= scroll_spped

    animation_counter += 1
    if animation_counter > 10:
        animation_counter = 0
        bird_frame_index += 1
        if bird_frame_index >= 2:
            bird_frame_index = 0
    rotated_bird = pygame.transform.rotate(bird_frames[bird_frame_index], -bird_velocity * 2)
    screen.blit(rotated_bird, bird_rect)
    screen.blit(ground, (ground_scroll, ground_y))

    if abs(ground_scroll) > 35:
        ground_scroll = 0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

# Update the display
    pygame.display.update()
pygame.quit()
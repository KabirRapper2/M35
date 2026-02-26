import pygame
import random

pygame.init()
clock = pygame.time.Clock()
FPS = 60
SCREEN_WIDTH = 864
SCREEN_HEIGHT = 936
GROUND_Y = 768

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Bird")

# 🎨 Load assets
bg = pygame.transform.scale(pygame.image.load("bg.png"), (SCREEN_WIDTH, SCREEN_HEIGHT))
ground = pygame.image.load("ground.png")
pipe_img = pygame.image.load("pipe.png").convert_alpha()

bird_frames = [pygame.image.load(f"bird{num}.png").convert_alpha() for num in range(1, 4)]

# 🔧 Game variables
scroll_speed = 4
gravity = 0.5
pipe_gap = 200
pipe_frequency = 1500  # milliseconds

def reset_game():
    """Reset all game variables for a new game"""
    return {
        'bird_rect': bird_frames[0].get_rect(center=(100, SCREEN_HEIGHT // 2)),
        'bird_velocity': 0,
        'bird_frame_index': 0,
        'animation_counter': 0,
        'ground_scroll': 0,
        'pipes': [],
        'passed_pipes': [],
        'last_pipe': pygame.time.get_ticks() - pipe_frequency,
        'score': 0,
        'game_over': False
    }

# Initialize game state
game = reset_game()
font = pygame.font.SysFont("Bauhaus 93", 60)

running = True
while running:
    clock.tick(FPS)
    
    # 🎨 Draw background
    screen.blit(bg, (0, 0))
    
    # 🎮 Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if game['game_over']:
                game = reset_game()  # 🔄 Restart!
            else:
                game['bird_velocity'] = -10  # 🦅 Jump!
    
    if not game['game_over']:
        # 🦅 Bird physics
        game['bird_velocity'] += gravity
        game['bird_velocity'] = min(game['bird_velocity'], 15)  # Cap fall speed
        game['bird_rect'].y += int(game['bird_velocity'])
        
        # 🔄 Bird animation
        game['animation_counter'] += 1
        if game['animation_counter'] > 10:
            game['animation_counter'] = 0
            game['bird_frame_index'] = (game['bird_frame_index'] + 1) % len(bird_frames)
        
        # 🌀 Rotate bird based on velocity
        rotated_bird = pygame.transform.rotate(
            bird_frames[game['bird_frame_index']], 
            -game['bird_velocity'] * 2
        )
        bird_rect_center = rotated_bird.get_rect(center=game['bird_rect'].center)
        
        # 🌍 Scroll ground
        game['ground_scroll'] = (game['ground_scroll'] - scroll_speed) % 35
        
        # 🚿 Generate new pipes
        time_now = pygame.time.get_ticks()
        if time_now - game['last_pipe'] > pipe_frequency:
            pipe_height = random.randint(-100, 100)
            mid_point = SCREEN_HEIGHT // 2 + pipe_height
            
            top_pipe = pipe_img.get_rect(midbottom=(SCREEN_WIDTH + 100, mid_point - pipe_gap // 2))
            bottom_pipe = pipe_img.get_rect(midtop=(SCREEN_WIDTH + 100, mid_point + pipe_gap // 2))
            game['pipes'].append((top_pipe, bottom_pipe))
            game['last_pipe'] = time_now
        
        # 🚿 Move and draw pipes
        for top_pipe, bottom_pipe in game['pipes']:
            top_pipe.x -= scroll_speed
            bottom_pipe.x -= scroll_speed
            
            screen.blit(pipe_img, top_pipe)
            screen.blit(pygame.transform.flip(pipe_img, False, True), bottom_pipe)
            
            # 💥 Collision detection
            if bird_rect_center.colliderect(top_pipe) or bird_rect_center.colliderect(bottom_pipe):
                game['game_over'] = True
            
            # 🏆 Score when passing pipe
            if top_pipe.right < game['bird_rect'].left and id((top_pipe, bottom_pipe)) not in game['passed_pipes']:
                game['score'] += 1
                game['passed_pipes'].append(id((top_pipe, bottom_pipe)))
        
        # 🧹 Remove off-screen pipes
        game['pipes'] = [pipe for pipe in game['pipes'] if pipe[0].right > -100]
        
        # 🚫 Check boundaries
        if game['bird_rect'].top <= 0 or game['bird_rect'].bottom >= GROUND_Y:
            game['game_over'] = True
        
        # 🎨 Draw ground and bird
        screen.blit(ground, (game['ground_scroll'], GROUND_Y))
        screen.blit(ground, (game['ground_scroll'] + 35, GROUND_Y))  # Seamless scroll!
        screen.blit(rotated_bird, bird_rect_center)
        
    else:
        # 💀 Game Over Screen
        game_over_text = font.render("Game Over", True, (255, 255, 255))
        restart_text = font.render("Press SPACE to Restart", True, (255, 255, 255))
        screen.blit(game_over_text, (SCREEN_WIDTH//2 - game_over_text.get_width()//2, SCREEN_HEIGHT//3))
        screen.blit(restart_text, (SCREEN_WIDTH//2 - restart_text.get_width()//2, SCREEN_HEIGHT//2))
    
    # 📊 Draw score (always visible)
    score_text = font.render(f"Score: {game['score']}", True, (255, 255, 255))
    screen.blit(score_text, (20, 20))
    
    # 🔄 Update display
    pygame.display.update()

pygame.quit()
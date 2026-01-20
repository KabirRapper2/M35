# Flappy Bird Game - AI Coding Instructions

## Project Overview
This is a Pygame-based Flappy Bird game implementation. The game is structured as a single main file with an event loop that handles rendering, physics, and user input. Asset files (PNG images) are loaded at startup and must be present in the working directory.

## Architecture & Key Components

### Game Loop Pattern
The game uses a classic `while running:` loop architecture:
- **Clock management**: FPS capped at 120 via `pygame.time.Clock()`
- **Screen dimensions**: 864x936 (width x height)
- **Ground position**: Fixed at y=768 (screen_height - 100)

### Physics System
- **Gravity**: Applied as constant 0.5 pixels/frame to `bird_velocity`
- **Scrolling**: Ground moves at 4 pixels/frame with reset threshold of 35 pixels (creates illusion of continuous motion)
- **Animation**: Bird cycles through 3 frames (bird1.png, bird2.png, bird3.png) for flapping animation

### Asset Dependencies
All assets must be in the working directory:
- `bg.png` - Background image
- `bird1.png`, `bird2.png`, `bird3.png` - Bird animation frames (loaded with `.convert_alpha()`)
- `ground.png` - Ground scrolling sprite
- `pipe.png` - Pipe obstacles (referenced in variable name, not yet implemented)
- `restart.png` - Restart UI (referenced, not yet implemented)

## Development Workflow

### Running the Game
```bash
python "M35 code.py"
```
Ensure all PNG assets are in the same directory as the script.

### Common Additions/Patterns
When extending this codebase:
- **Bird input**: Add `pygame.KEYDOWN` events (e.g., SPACE for flap) in the event loop
- **Physics updates**: Apply gravity and collision after event handling but before rendering
- **New entities**: Use same pattern as bird animation (frame list, index counter, animation_counter)
- **Scrolling mechanics**: Mirror the ground scroll pattern for pipes (offset by scroll value, reset threshold)

## Code Conventions
- **Typo in variable**: `scroll_spped` (should be `scroll_speed`) - maintain this spelling to avoid breaking references
- **Constants**: Game settings at top (fps=120, screen dimensions, gravity, scroll_speed)
- **Screen space**: Y increases downward; ground_y=768 is collision boundary
- **Image loading**: Use `.convert_alpha()` for transparent assets (bird frames)

## Integration Points
- **Pygame events**: Handled in event loop (currently only QUIT event)
- **Display updates**: Always call `pygame.display.update()` at end of loop after all draws
- **Asset paths**: Relative to script execution directory - coordinate with how the project is run

## Key Implementation Notes
1. Bird animation counter and frame cycling logic is structure ready but animation display not yet implemented in rendering
2. Collision detection system not yet implemented (will compare bird position against pipe positions)
3. Scoring system needs integration
4. Pipes haven't been added to game loop yet - will follow ground scrolling pattern

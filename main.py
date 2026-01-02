import pygame
import sys
from Simulation import Simulation

# Settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
CELL_SIZE = 10
FPS = 12

def main():
    pygame.init()
    window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Conway's Game of Life")
    clock = pygame.time.Clock()
    
    simulation = Simulation(SCREEN_WIDTH, SCREEN_HEIGHT, CELL_SIZE)
    
    running = True
    
    while running:
        clock.tick(FPS)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.KEYDOWN:
                # `space` to start/stop
                if event.key == pygame.K_SPACE:
                    if simulation.is_running(): simulation.stop()
                    else: simulation.start()
                # `ctrl + c` to clear
                elif event.key == pygame.K_c:
                    simulation.clear()
                # `ctrl + r` to random fill
                elif event.key == pygame.K_r:
                    simulation.create_random()
                    
            mouse_buttons = pygame.mouse.get_pressed()
            # Right-click to erase, Left-click to draw
            if mouse_buttons[0] or mouse_buttons[2]:  
                pos = pygame.mouse.get_pos()
                col = pos[0] // CELL_SIZE
                row = pos[1] // CELL_SIZE
                
                if 0 <= row < simulation.rows and 0 <= col < simulation.cols:
                    if mouse_buttons[0]:
                        simulation.grid.grid[row, col] = 1 # Draw cell
                    elif mouse_buttons[2]:
                        simulation.grid.grid[row, col] = 0 # Erase cell

        if simulation.is_running():
            simulation.update()
        
        window.fill((0,0, 0))
        simulation.draw(window)
        pygame.display.flip()
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
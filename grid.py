import pygame
import numpy as np

class Grid:
    def __init__(self, rows, cols, cell_size):
        self.rows = rows
        self.cols = cols
        self.cell_size = cell_size
        self.grid = np.zeros((self.rows, self.cols), dtype=int)

    def draw(self, window):
        # array of shape (rows, cols, 3) for RGB colors
        img_array = np.zeros((self.rows, self.cols, 3), dtype=np.uint8)
        
        
        img_array[self.grid == 1] = [0, 255, 0]
        img_array[self.grid == 0] = [50, 50, 50] 

        # draw the grid using pygame's surfarray for efficiency
        surface = pygame.surfarray.make_surface(img_array.swapaxes(0, 1))

        # scale the surface to the correct size
        scaled_surface = pygame.transform.scale(surface, (self.cols * self.cell_size, self.rows * self.cell_size))
        
        window.blit(scaled_surface, (0, 0))
        
    def fill_random(self):
        self.grid = np.random.choice([0, 1], size=(self.rows, self.cols), p=[0.8, 0.2])

    def clear(self):
        self.grid.fill(0)

    def toggle_cell(self, row, col):
        if 0 <= row < self.rows and 0 <= col < self.cols:
            self.grid[row, col] = 1 - self.grid[row, col]
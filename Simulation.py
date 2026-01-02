import numpy as np
from grid import Grid

class Simulation:
    def __init__(self, width, height, cell_size):
        self.running = False
        self.grid = Grid(width, height, cell_size)
        self.temp_grid = Grid(width, height, cell_size)
        self.rows = self.grid.rows
        self.cols = self.grid.cols

    def is_running(self):
        return self.running
    
    def start(self):
        self.running = True

    def stop(self):
        self.running = False

    def clear(self):
        if not self.running:
            self.grid.clear()

    def draw(self, window):
        self.grid.draw(window)

    def toggle_cell(self, row, col):
        if not self.running:
            self.grid.toggle_cell(row, col)

    def create_random(self):
        if not self.running:
            self.grid.fill_random()

    def count_live_neighbors(self):
        # Adding padding to handle edge cells
        padded_grid = np.pad(self.grid.grid, pad_width=1, mode='constant', constant_values=0)
        # Sum of all 8 neighbors 
        return (
            padded_grid[:-2, :-2]  + padded_grid[:-2, 1:-1] + padded_grid[:-2, 2:] +
            padded_grid[1:-1, :-2]                         + padded_grid[1:-1, 2:] +
            padded_grid[2:, :-2]   + padded_grid[2:, 1:-1] + padded_grid[2:, 2:]
        )

    def update(self):
        if self.running:
            neighbors = self.count_live_neighbors()
            
            cells = self.grid.grid
            new_state = np.where(
                ((cells == 1) & ((neighbors == 2) | (neighbors == 3))) |
                ((cells == 0) & (neighbors == 3)), 
                1, 0
            )
            
            self.temp_grid.grid = new_state
            
            self.grid.grid, self.temp_grid.grid = self.temp_grid.grid, self.grid.grid
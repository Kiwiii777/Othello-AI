import pygame


class OthelloView:
    def __init__(self, screen_width=640):
        self.screen_width = screen_width
        self.cell_size = screen_width // 8
        self.screen = pygame.display.set_mode((screen_width, screen_width))
        pygame.display.set_caption("Othello")

    def render(self, model):
        self.screen.fill((30, 30, 30))
        board_rect = pygame.Rect(0, 0, self.screen_width, self.screen_width)
        pygame.draw.rect(self.screen, (34, 139, 34), board_rect)

        for i in range(9):
            pos = i * self.cell_size
            pygame.draw.line(self.screen, (0, 0, 0), (pos, 0), (pos, self.screen_width), 2)
            pygame.draw.line(self.screen, (0, 0, 0), (0, pos), (self.screen_width, pos), 2)

        radius = self.cell_size // 2 - 6
        for row in range(8):
            for col in range(8):
                cell = model.grid[row][col]
                if cell != '.':
                    center_x = col * self.cell_size + self.cell_size // 2
                    center_y = row * self.cell_size + self.cell_size // 2
                    color = (15, 15, 15) if cell == 'B' else (245, 245, 245)
                    pygame.draw.circle(self.screen, color, (center_x, center_y), radius)

        if not model.is_terminal():
            for row, col in model.get_valid_moves(model.current_player):
                center_x = col * self.cell_size + self.cell_size // 2
                center_y = row * self.cell_size + self.cell_size // 2
                pygame.draw.circle(self.screen, (220, 220, 100), (center_x, center_y), 8, 2)

        pygame.display.flip()
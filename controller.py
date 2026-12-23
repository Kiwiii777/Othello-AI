import pygame


class Controller:
    def __init__(self, model, view, black_agent, white_agent):
        self.model = model
        self.view = view
        self.agents = {'B': black_agent, 'W': white_agent}
        self.cell_size = view.cell_size

    def run(self):
        clock = pygame.time.Clock()
        running = True

        while running:
            self.view.render(self.model)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN and not self.model.is_terminal():
                    current_agent = self.agents[self.model.current_player]
                    if current_agent.is_human:
                        mouse_x, mouse_y = event.pos
                        col = mouse_x // self.cell_size
                        row = mouse_y // self.cell_size
                        if 0 <= row < 8 and 0 <= col < 8:
                            self.model.make_move(row, col, self.model.current_player)

            if not running:
                break

            if not self.model.is_terminal():
                current_agent = self.agents[self.model.current_player]
                if not current_agent.is_human:
                    self.view.render(self.model)
                    move = current_agent.get_move(self.model)
                    if move is not None:
                        self.model.make_move(move[0], move[1], self.model.current_player)

            clock.tick(30)

        pygame.quit()
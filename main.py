import pygame
from model import OthelloModel
from view import OthelloView
from controller import Controller
from agent import HumanPlayer, RandomAgent, MinimaxAgent


def main():
    pygame.init()
    model = OthelloModel()
    view = OthelloView(screen_width=640)
    black_agent = MinimaxAgent(player='B')
    white_agent = MinimaxAgent(player='W', depth=3)
    controller = Controller(model, view, black_agent, white_agent)
    controller.run()


if __name__ == "__main__":
    main()
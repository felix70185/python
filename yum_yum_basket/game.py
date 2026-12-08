import os
import sys

import pygame

from entities.basket import Basket
from game_state import GameState
from game_status import GameStatus
from hud import HUD
from product_manager import ProductManager
from resource_manager import ResourceManager

class Game:
    WIDTH = 800
    HEIGHT = 600

    PRODUCTS = {}
    ENTITIES = []

    def __init__(self):

        pygame.init()
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Ням Ням Корзинка")
        self.state = GameState()
        self.font = pygame.font.Font(None, 28)
        self.hud = HUD(self.font)
        self.running = True
        # self.game_status = GameStatus.MENU
        self.game_status = GameStatus.PLAYING
        self._resource_manager = ResourceManager()

        self.basket = Basket(self.WIDTH, self.HEIGHT, self._resource_manager)
        self.ENTITIES.append(self.basket)
        self.product_manager = ProductManager(self._resource_manager)
        self.next_level_score = 3
        self.background = self._resource_manager.load_image("background.png", (self.WIDTH, self.HEIGHT) )
        self.hud = HUD(self.font)

    def run(self):
        clock = pygame.time.Clock()

        while self.running:
            delta_time = clock.tick(60)

            self.handle_events()
            if self.state.lives == 0:
                self.game_status = GameStatus.GAME_OVER

            if self.game_status == GameStatus.PLAYING:
                self.update(delta_time)

            self.draw()

        pygame.quit()

    def update(self, delta_time):
        self.check_level_up()

        self.product_manager.update(delta_time, self.state)
        self.basket.update(delta_time)

        self.product_manager.check_collision(self.basket, self.HEIGHT, self.state)

        self.product_manager.cleanup()
        # TODO product_manager.apply_changes(state)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def draw(self):
        self.screen.blit(self.background, (0, 0))

        #self.screen.fill((30, 30, 30)) 
        if self.game_status != GameStatus.GAME_OVER:
            self.basket.draw(self.screen)
            self.product_manager.draw(self.screen)
        self.hud.draw(self.screen, self.state)
        pygame.display.flip()

    def check_level_up(self):
        if self.state.score >= self.next_level_score:
            self.next_level_score = self.state.level*5
            self.state.level_up()

    def game_start(self):
        self.basket.reset()
        self.product_manager.reset()
        self.state.reset()
        self.next_level_score = 3
        self.game_status = GameStatus.PLAYING
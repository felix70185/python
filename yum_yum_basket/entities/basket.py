import pygame
from entity import Entity
from resource_manager import ResourceManager

class Basket(Entity):
    WIDTH = 90
    HEIGHT = 25
    SPEED = 600

    def __init__(self, screen_width, screen_height, res_manager):
        self.screen_width = screen_width
        self.screen_height = screen_height

        super().__init__(0, 0, self.WIDTH, self.HEIGHT)
        self._image = res_manager.load_image("basket.png")

        self.reset()


    def update(self, delta_time):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.rect.x -= self.SPEED * delta_time / 1000

        if keys[pygame.K_RIGHT]:
            self.rect.x += self.SPEED * delta_time / 1000

        if self.rect.left < 0:
            self.rect.left = 0

        if self.rect.right > self.screen_width:
            self.rect.right = self.screen_width

    def draw(self, screen):
        screen.blit(self._image, self._rect)

    def reset(self):
        self.rect.x = (self.screen_width - self.WIDTH) // 2
        self.rect.y = self.screen_height - 60


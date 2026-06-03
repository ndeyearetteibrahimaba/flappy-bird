import pygame
import random

PIPE_COLOR = (34, 139, 34)
PIPE_DARK = (20, 100, 20)
PIPE_CAP_COLOR = (25, 120, 25)


class Pipe:
    WIDTH = 70
    GAP = 180
    SPEED = 3
    CAP_HEIGHT = 20

    def __init__(self, x, screen_height, theme="default"):
        self.x = x
        self.screen_height = screen_height
        self.theme = theme
        min_h = 60
        max_h = screen_height - self.GAP - min_h - 80
        self.top_height = random.randint(min_h, max_h)
        self.bottom_y = self.top_height + self.GAP
        self.passed = False

    def move(self, slow=False):
        speed = self.SPEED * (0.5 if slow else 1)
        self.x -= speed

    def draw(self, screen):
        color = PIPE_COLOR
        dark = PIPE_DARK
        cap = PIPE_CAP_COLOR
        if self.theme == "Night Theme":
            color = (30, 80, 120)
            dark = (20, 60, 100)
            cap = (25, 70, 110)
        elif self.theme == "Space Theme":
            color = (80, 30, 120)
            dark = (60, 20, 100)
            cap = (70, 25, 110)

        # Top pipe
        pygame.draw.rect(screen, color, (self.x, 0, self.WIDTH, self.top_height))
        pygame.draw.rect(screen, dark, (self.x, 0, 6, self.top_height))
        pygame.draw.rect(screen, cap, (self.x - 5, self.top_height - self.CAP_HEIGHT, self.WIDTH + 10, self.CAP_HEIGHT))

        # Bottom pipe
        bottom_h = self.screen_height - self.bottom_y
        pygame.draw.rect(screen, color, (self.x, self.bottom_y, self.WIDTH, bottom_h))
        pygame.draw.rect(screen, dark, (self.x, self.bottom_y, 6, bottom_h))
        pygame.draw.rect(screen, cap, (self.x - 5, self.bottom_y, self.WIDTH + 10, self.CAP_HEIGHT))

    def get_rects(self):
        top_rect = pygame.Rect(self.x, 0, self.WIDTH, self.top_height)
        bottom_rect = pygame.Rect(self.x, self.bottom_y, self.WIDTH, self.screen_height - self.bottom_y)
        return top_rect, bottom_rect

    def is_off_screen(self):
        return self.x + self.WIDTH < 0

import pygame
import random


class PowerUp:
    SIZE = 30
    TYPES = ["invincibility", "slow", "multiplier"]
    COLORS = {
        "invincibility": (255, 215, 0),
        "slow": (100, 200, 255),
        "multiplier": (255, 100, 200),
    }
    SYMBOLS = {
        "invincibility": "★",
        "slow": "⏱",
        "multiplier": "x2",
    }

    def __init__(self, x, y, ptype=None):
        self.x = x
        self.y = y
        self.ptype = ptype or random.choice(self.TYPES)
        self.collected = False
        self.bob_offset = 0
        self.bob_dir = 1

    def update(self):
        self.bob_offset += 0.1 * self.bob_dir
        if abs(self.bob_offset) > 6:
            self.bob_dir *= -1
        self.x -= 3

    def draw(self, screen, font):
        if self.collected:
            return
        color = self.COLORS[self.ptype]
        cy = int(self.y + self.bob_offset)
        pygame.draw.circle(screen, color, (int(self.x), cy), self.SIZE // 2 + 4)
        pygame.draw.circle(screen, (255, 255, 255), (int(self.x), cy), self.SIZE // 2 + 4, 2)
        label = font.render(self.SYMBOLS[self.ptype], True, (30, 30, 30))
        screen.blit(label, label.get_rect(center=(int(self.x), cy)))

    def get_rect(self):
        return pygame.Rect(self.x - self.SIZE // 2, self.y + self.bob_offset - self.SIZE // 2,
                           self.SIZE, self.SIZE)

    def is_off_screen(self):
        return self.x + self.SIZE < 0

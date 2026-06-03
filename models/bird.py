import pygame
import math


BIRD_COLORS = {
    "default": (255, 200, 0),
    "Red Bird": (220, 50, 50),
    "Blue Bird": (50, 120, 220),
    "Golden Bird": (255, 215, 0),
}


class Bird:
    WIDTH = 40
    HEIGHT = 30
    GRAVITY = 0.5
    JUMP_STRENGTH = -9
    MAX_FALL_SPEED = 12
    ROTATION_CAP = 30
    ROTATION_DOWN = -90

    def __init__(self, x, y, skin="default"):
        self.x = x
        self.y = y
        self.vel_y = 0
        self.angle = 0
        self.skin = skin
        self.alive = True
        self.invincible = False
        self.invincible_timer = 0
        self.score_multiplier = 1
        self.score_multiplier_timer = 0
        self.slow_timer = 0
        self.flap_frame = 0
        self.flap_anim_timer = 0

    def jump(self):
        self.vel_y = self.JUMP_STRENGTH
        self.angle = self.ROTATION_CAP

    def update(self, slow=False):
        gravity = self.GRAVITY * (0.5 if slow or self.slow_timer > 0 else 1)
        self.vel_y += gravity
        self.vel_y = min(self.vel_y, self.MAX_FALL_SPEED)
        self.y += self.vel_y

        # Rotation
        if self.vel_y < 0:
            self.angle = min(self.angle + 4, self.ROTATION_CAP)
        else:
            self.angle = max(self.angle - 4, self.ROTATION_DOWN)

        # Timers
        if self.invincible_timer > 0:
            self.invincible_timer -= 1
            if self.invincible_timer <= 0:
                self.invincible = False
        if self.score_multiplier_timer > 0:
            self.score_multiplier_timer -= 1
            if self.score_multiplier_timer <= 0:
                self.score_multiplier = 1
        if self.slow_timer > 0:
            self.slow_timer -= 1

        # Flap animation
        self.flap_anim_timer += 1
        if self.flap_anim_timer > 8:
            self.flap_anim_timer = 0
            self.flap_frame = (self.flap_frame + 1) % 3

    def draw(self, screen):
        color = BIRD_COLORS.get(self.skin, BIRD_COLORS["default"])
        blink = self.invincible and (pygame.time.get_ticks() // 100) % 2 == 0
        if blink:
            color = (255, 255, 255)

        # Draw bird as rotated ellipse surface
        surf = pygame.Surface((self.WIDTH + 10, self.HEIGHT + 10), pygame.SRCALPHA)

        # Body
        pygame.draw.ellipse(surf, color, (5, 5, self.WIDTH, self.HEIGHT))

        # Eye
        eye_color = (30, 30, 30)
        pygame.draw.circle(surf, (255, 255, 255), (self.WIDTH - 4, 12), 6)
        pygame.draw.circle(surf, eye_color, (self.WIDTH - 2, 13), 3)

        # Beak (wing frames)
        wing_offsets = [10, 5, 15]
        wing_y = self.HEIGHT // 2 + wing_offsets[self.flap_frame]
        wing_color = tuple(max(0, c - 60) for c in color)
        pygame.draw.ellipse(surf, wing_color, (8, wing_y - 5, 20, 10))

        # Beak
        beak_color = (255, 150, 0)
        pygame.draw.polygon(surf, beak_color, [
            (self.WIDTH + 2, 14),
            (self.WIDTH + 10, 17),
            (self.WIDTH + 2, 20),
        ])

        rotated = pygame.transform.rotate(surf, self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        screen.blit(rotated, rect)

    def get_mask(self):
        rect = pygame.Rect(
            self.x - self.WIDTH // 2 + 4,
            self.y - self.HEIGHT // 2 + 4,
            self.WIDTH - 8,
            self.HEIGHT - 8,
        )
        return rect

    def activate_invincibility(self, frames=300):
        self.invincible = True
        self.invincible_timer = frames

    def activate_slow(self, frames=300):
        self.slow_timer = frames

    def activate_multiplier(self, multiplier=2, frames=300):
        self.score_multiplier = multiplier
        self.score_multiplier_timer = frames

import pygame


class CollisionManager:
    GROUND_Y = None  # Set at runtime

    @staticmethod
    def check_pipe_collision(bird, pipes):
        if bird.invincible:
            return False
        bird_rect = bird.get_mask()
        for pipe in pipes:
            top_rect, bottom_rect = pipe.get_rects()
            if bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect):
                return True
        return False

    @staticmethod
    def check_ground_collision(bird, ground_y):
        return bird.y + 15 >= ground_y

    @staticmethod
    def check_ceiling_collision(bird):
        return bird.y - 15 <= 0

    @staticmethod
    def check_powerup_collision(bird, powerups):
        bird_rect = bird.get_mask()
        collected = []
        for pu in powerups:
            if not pu.collected and bird_rect.colliderect(pu.get_rect()):
                pu.collected = True
                collected.append(pu)
        return collected

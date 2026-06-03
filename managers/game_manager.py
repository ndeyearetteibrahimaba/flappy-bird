import pygame
import random
from models.bird import Bird
from models.pipe import Pipe
from models.powerup import PowerUp
from managers.score_manager import ScoreManager
from managers.collision_manager import CollisionManager

PIPE_SPAWN_INTERVAL = 1600  # ms


class GameState:
    WAITING = "waiting"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"


class GameManager:
    def __init__(self, screen_width, screen_height, skin="default", theme="default"):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.ground_y = screen_height - 60
        self.skin = skin
        self.theme = theme
        self.state = GameState.WAITING
        self.bird = None
        self.pipes = []
        self.powerups = []
        self.score_manager = ScoreManager()
        self.last_pipe_time = 0
        self.last_powerup_time = 0
        self.ground_scroll = 0
        self.bg_scroll = 0
        self._setup()

    def _setup(self):
        bird_x = self.screen_width // 4
        bird_y = self.screen_height // 2
        self.bird = Bird(bird_x, bird_y, self.skin)
        self.pipes = []
        self.powerups = []
        self.score_manager.reset()
        self.last_pipe_time = pygame.time.get_ticks() + 1000
        self.last_powerup_time = pygame.time.get_ticks() + 3000

    def start(self):
        self.state = GameState.PLAYING

    def pause(self):
        if self.state == GameState.PLAYING:
            self.state = GameState.PAUSED

    def resume(self):
        if self.state == GameState.PAUSED:
            self.state = GameState.PLAYING

    def restart(self):
        self._setup()
        self.state = GameState.PLAYING

    def handle_jump(self):
        if self.state == GameState.WAITING:
            self.state = GameState.PLAYING
        if self.state == GameState.PLAYING:
            self.bird.jump()

    def update(self):
        if self.state != GameState.PLAYING:
            return

        now = pygame.time.get_ticks()
        slow = self.bird.slow_timer > 0

        self.bird.update(slow)
        self.ground_scroll = (self.ground_scroll - (3 if not slow else 1.5)) % self.screen_width
        self.bg_scroll = (self.bg_scroll - (0.5 if not slow else 0.25)) % self.screen_width

        # Spawn pipes
        if now - self.last_pipe_time > PIPE_SPAWN_INTERVAL:
            self.pipes.append(Pipe(self.screen_width + 10, self.ground_y, self.theme))
            self.last_pipe_time = now

        # Spawn powerups occasionally
        if now - self.last_powerup_time > 8000 + random.randint(0, 5000):
            gap_y = None
            if self.pipes:
                last_pipe = self.pipes[-1]
                gap_y = last_pipe.top_height + Pipe.GAP // 2
            else:
                gap_y = self.screen_height // 2
            self.powerups.append(PowerUp(self.screen_width + 10, gap_y))
            self.last_powerup_time = now

        # Move pipes
        for pipe in self.pipes:
            pipe.move(slow)
        self.pipes = [p for p in self.pipes if not p.is_off_screen()]

        # Move powerups
        for pu in self.powerups:
            pu.update()
        self.powerups = [pu for pu in self.powerups if not pu.is_off_screen() and not pu.collected]

        # Scoring
        for pipe in self.pipes:
            if not pipe.passed and pipe.x + Pipe.WIDTH < self.bird.x:
                pipe.passed = True
                self.score_manager.add_point(self.bird.score_multiplier)

        # Collect powerups
        collected = CollisionManager.check_powerup_collision(self.bird, self.powerups)
        for pu in collected:
            if pu.ptype == "invincibility":
                self.bird.activate_invincibility()
            elif pu.ptype == "slow":
                self.bird.activate_slow()
            elif pu.ptype == "multiplier":
                self.bird.activate_multiplier()

        # Collisions
        if (CollisionManager.check_pipe_collision(self.bird, self.pipes)
                or CollisionManager.check_ground_collision(self.bird, self.ground_y)
                or CollisionManager.check_ceiling_collision(self.bird)):
            self.bird.alive = False
            self.state = GameState.GAME_OVER

    def draw(self, screen, fonts):
        self._draw_background(screen)
        for pipe in self.pipes:
            pipe.draw(screen)
        self._draw_ground(screen)
        for pu in self.powerups:
            pu.draw(screen, fonts["small"])
        self.bird.draw(screen)
        if self.state in (GameState.PLAYING, GameState.PAUSED, GameState.WAITING):
            self.score_manager.draw(screen, fonts["score"])
        if self.state == GameState.PAUSED:
            self._draw_pause_overlay(screen, fonts["medium"])
        if self.state == GameState.WAITING:
            self._draw_start_hint(screen, fonts["medium"])
        self._draw_powerup_hud(screen, fonts["small"])

    def _draw_background(self, screen):
        if self.theme == "Night Theme":
            screen.fill((15, 15, 40))
            self._draw_stars(screen)
        elif self.theme == "Space Theme":
            screen.fill((5, 5, 20))
            self._draw_stars(screen, color=(200, 180, 255))
        else:
            sky_top = (100, 180, 255)
            sky_bot = (180, 230, 255)
            for y in range(self.ground_y):
                ratio = y / self.ground_y
                r = int(sky_top[0] + (sky_bot[0] - sky_top[0]) * ratio)
                g = int(sky_top[1] + (sky_bot[1] - sky_top[1]) * ratio)
                b = int(sky_top[2] + (sky_bot[2] - sky_top[2]) * ratio)
                pygame.draw.line(screen, (r, g, b), (0, y), (screen.get_width(), y))
            self._draw_clouds(screen)

    def _draw_stars(self, screen, color=(255, 255, 220)):
        import math
        seed_positions = [(100, 50), (200, 30), (350, 80), (500, 20), (600, 60),
                          (150, 120), (400, 40), (550, 100), (50, 150), (700, 70)]
        for i, (x, y) in enumerate(seed_positions):
            offset = int(self.bg_scroll * (0.3 + i * 0.05)) % self.screen_width
            sx = (x - offset) % self.screen_width
            pygame.draw.circle(screen, color, (sx, y), 1 + (i % 2))

    def _draw_clouds(self, screen):
        for i in range(3):
            cx = (200 + i * 250 - int(self.bg_scroll * 0.3)) % (self.screen_width + 200) - 100
            cy = 60 + i * 30
            for dx, dy, r in [(0, 0, 35), (-28, 10, 25), (28, 10, 25), (0, 20, 28)]:
                pygame.draw.circle(screen, (240, 245, 255), (cx + dx, cy + dy), r)

    def _draw_ground(self, screen):
        ground_color = (210, 170, 100)
        grass_color = (80, 160, 60)
        if self.theme == "Night Theme":
            ground_color = (60, 60, 80)
            grass_color = (40, 60, 40)
        elif self.theme == "Space Theme":
            ground_color = (40, 20, 60)
            grass_color = (60, 30, 80)

        pygame.draw.rect(screen, ground_color,
                         (0, self.ground_y, self.screen_width, self.screen_height - self.ground_y))
        pygame.draw.rect(screen, grass_color,
                         (0, self.ground_y, self.screen_width, 12))
        for i in range(0, self.screen_width, 30):
            x = (i + int(self.ground_scroll)) % self.screen_width
            pygame.draw.line(screen, (180, 140, 80), (x, self.ground_y + 15), (x + 10, self.ground_y + 30), 2)

    def _draw_pause_overlay(self, screen, font):
        overlay = pygame.Surface((screen.get_width(), screen.get_height()), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        screen.blit(overlay, (0, 0))
        txt = font.render("PAUSED", True, (255, 255, 255))
        screen.blit(txt, txt.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 - 20)))
        hint = font.render("Press P to resume", True, (200, 200, 200))
        screen.blit(hint, hint.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 + 20)))

    def _draw_start_hint(self, screen, font):
        txt = font.render("Press SPACE to start!", True, (255, 255, 255))
        shadow = font.render("Press SPACE to start!", True, (0, 0, 0))
        cx = screen.get_width() // 2
        cy = screen.get_height() // 2 + 60
        screen.blit(shadow, shadow.get_rect(center=(cx + 2, cy + 2)))
        screen.blit(txt, txt.get_rect(center=(cx, cy)))

    def _draw_powerup_hud(self, screen, font):
        x = 10
        y = 60
        if self.bird.invincible_timer > 0:
            secs = self.bird.invincible_timer // 60
            t = font.render(f"★ {secs}s", True, (255, 215, 0))
            screen.blit(t, (x, y))
            y += 22
        if self.bird.slow_timer > 0:
            secs = self.bird.slow_timer // 60
            t = font.render(f"⏱ {secs}s", True, (100, 200, 255))
            screen.blit(t, (x, y))
            y += 22
        if self.bird.score_multiplier_timer > 0:
            secs = self.bird.score_multiplier_timer // 60
            t = font.render(f"x{self.bird.score_multiplier} {secs}s", True, (255, 100, 200))
            screen.blit(t, (x, y))

    def get_score(self):
        return self.score_manager.get_score()

    def get_pipes_passed(self):
        return self.score_manager.get_pipes_passed()

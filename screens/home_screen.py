import pygame
from screens.base_screen import BaseScreen


class HomeScreen(BaseScreen):
    def __init__(self, screen, fonts, user, profile):
        super().__init__(screen, fonts)
        self.user = user
        self.profile = profile
        W, H = screen.get_width(), screen.get_height()
        cx = W // 2
        self.play_btn = pygame.Rect(cx - 120, H // 2 - 30, 240, 55)
        self.shop_btn = pygame.Rect(cx - 120, H // 2 + 45, 240, 45)
        self.challenges_btn = pygame.Rect(cx - 120, H // 2 + 105, 240, 45)
        self.profile_btn = pygame.Rect(cx - 120, H // 2 + 165, 240, 45)
        self.logout_btn = pygame.Rect(cx - 80, H - 60, 160, 36)
        self.bird_anim = 0
        self.bird_dir = 1

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.play_btn.collidepoint(event.pos):
                self.next_screen = "game"
            elif self.shop_btn.collidepoint(event.pos):
                self.next_screen = "shop"
            elif self.challenges_btn.collidepoint(event.pos):
                self.next_screen = "challenges"
            elif self.profile_btn.collidepoint(event.pos):
                self.next_screen = "profile"
            elif self.logout_btn.collidepoint(event.pos):
                self.next_screen = "login"

    def update(self):
        self.bird_anim += 0.05 * self.bird_dir
        if abs(self.bird_anim) > 8:
            self.bird_dir *= -1

    def draw(self):
        self.draw_bg_gradient()
        self.draw_title("🐦 Flappy Bird", 60)

        # Animated bird preview
        W = self.screen.get_width()
        bx, by = W // 2, 120 + int(self.bird_anim)
        pygame.draw.ellipse(self.screen, (255, 200, 0), (bx - 22, by - 14, 44, 28))
        pygame.draw.circle(self.screen, (255, 255, 255), (bx + 14, by - 5), 7)
        pygame.draw.circle(self.screen, (30, 30, 30), (bx + 16, by - 4), 3)
        pygame.draw.polygon(self.screen, (255, 150, 0), [(bx + 20, by + 1), (bx + 30, by + 4), (bx + 20, by + 7)])

        # Stats bar
        stats = self.fonts["small"].render(
            f"💰 {self.profile.coins}   💎 {self.profile.diamonds}   🏆 {self.profile.best_score}",
            True, (255, 220, 100)
        )
        self.screen.blit(stats, stats.get_rect(center=(W // 2, 155)))

        greeting = self.fonts["medium"].render(f"Welcome, {self.user.username}!", True, (200, 220, 255))
        self.screen.blit(greeting, greeting.get_rect(center=(W // 2, 190)))

        self.draw_button("▶  PLAY", self.play_btn, color=(40, 160, 80), hover_color=(60, 200, 100))
        self.draw_button("🛒  Shop", self.shop_btn, color=(150, 80, 20), hover_color=(190, 110, 30))
        self.draw_button("🎯  Challenges", self.challenges_btn, color=(80, 40, 160), hover_color=(110, 60, 200))
        self.draw_button("👤  Profile", self.profile_btn, color=(40, 80, 160), hover_color=(60, 110, 200))
        self.draw_button("Logout", self.logout_btn, color=(100, 40, 40), hover_color=(150, 60, 60))

import pygame
from screens.base_screen import BaseScreen


class ProfileScreen(BaseScreen):
    def __init__(self, screen, fonts, user, profile):
        super().__init__(screen, fonts)
        self.user = user
        self.profile = profile
        W, H = screen.get_width(), screen.get_height()
        self.back_btn = pygame.Rect(W // 2 - 80, H - 70, 160, 40)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.back_btn.collidepoint(event.pos):
                self.next_screen = "home"
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.next_screen = "home"

    def draw(self):
        self.draw_bg_gradient()
        self.draw_title("👤 Profile", 50)
        W, H = self.screen.get_width(), self.screen.get_height()
        cx = W // 2

        lines = [
            ("Username", self.user.username),
            ("Email", self.user.email),
            ("Coins 💰", str(self.profile.coins)),
            ("Diamonds 💎", str(self.profile.diamonds)),
            ("Best Score 🏆", str(self.profile.best_score)),
            ("Total Games 🎮", str(self.profile.total_games)),
            ("Achievements", str(len(self.profile.achievements))),
        ]

        card_rect = pygame.Rect(cx - 200, 100, 400, len(lines) * 42 + 20)
        pygame.draw.rect(self.screen, (30, 30, 60), card_rect, border_radius=12)
        pygame.draw.rect(self.screen, (80, 80, 150), card_rect, 2, border_radius=12)

        for i, (label, value) in enumerate(lines):
            y = card_rect.y + 15 + i * 42
            lbl = self.fonts["small"].render(label, True, (160, 160, 220))
            val = self.fonts["small"].render(value, True, (255, 255, 255))
            self.screen.blit(lbl, (card_rect.x + 20, y))
            self.screen.blit(val, (card_rect.right - val.get_width() - 20, y))
            if i < len(lines) - 1:
                pygame.draw.line(self.screen, (60, 60, 100),
                                 (card_rect.x + 10, y + 34), (card_rect.right - 10, y + 34))

        if self.profile.achievements:
            ach_y = card_rect.bottom + 20
            ach_title = self.fonts["small"].render("Achievements unlocked:", True, (200, 200, 100))
            self.screen.blit(ach_title, ach_title.get_rect(center=(cx, ach_y)))
            for j, ach in enumerate(self.profile.achievements[:4]):
                a = self.fonts["small"].render(f"✓ {ach}", True, (100, 255, 100))
                self.screen.blit(a, a.get_rect(center=(cx, ach_y + 25 + j * 22)))

        self.draw_button("← Back", self.back_btn)

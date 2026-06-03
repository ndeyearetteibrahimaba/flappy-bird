import pygame
from screens.base_screen import BaseScreen
from models.challenge import Challenge


class ChallengeScreen(BaseScreen):
    def __init__(self, screen, fonts, user, profile):
        super().__init__(screen, fonts)
        self.user = user
        self.profile = profile
        self.challenge = Challenge(user.id)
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
        self.draw_title("🎯 Challenges", 50)
        W, H = self.screen.get_width(), self.screen.get_height()
        cx = W // 2
        challenges = self.challenge.get_all()

        for i, ch in enumerate(challenges):
            y = 110 + i * 115
            card = pygame.Rect(cx - 220, y, 440, 100)
            bg = (20, 60, 20) if ch["completed"] else (30, 30, 60)
            border = (60, 200, 60) if ch["completed"] else (80, 80, 150)
            pygame.draw.rect(self.screen, bg, card, border_radius=10)
            pygame.draw.rect(self.screen, border, card, 2, border_radius=10)

            title_color = (100, 255, 100) if ch["completed"] else (255, 220, 50)
            title = self.fonts["medium"].render(
                ("✓ " if ch["completed"] else "") + ch["name"], True, title_color
            )
            self.screen.blit(title, (card.x + 15, card.y + 12))

            desc = self.fonts["small"].render(ch["description"], True, (180, 180, 200))
            self.screen.blit(desc, (card.x + 15, card.y + 40))

            progress = ch["progress"]
            target = ch["target"]
            ratio = min(progress / target, 1.0)
            bar_rect = pygame.Rect(card.x + 15, card.y + 68, 300, 14)
            pygame.draw.rect(self.screen, (50, 50, 80), bar_rect, border_radius=7)
            if ratio > 0:
                fill = pygame.Rect(bar_rect.x, bar_rect.y, int(300 * ratio), 14)
                color = (60, 200, 60) if ch["completed"] else (80, 150, 255)
                pygame.draw.rect(self.screen, color, fill, border_radius=7)
            progress_txt = self.fonts["small"].render(f"{progress}/{target}", True, (200, 200, 200))
            self.screen.blit(progress_txt, (card.x + 325, card.y + 65))

            reward_parts = []
            if ch["reward_coins"]:
                reward_parts.append(f"+{ch['reward_coins']}💰")
            if ch["reward_diamonds"]:
                reward_parts.append(f"+{ch['reward_diamonds']}💎")
            if reward_parts:
                rwd = self.fonts["small"].render(" ".join(reward_parts), True, (255, 200, 50))
                self.screen.blit(rwd, (card.right - rwd.get_width() - 12, card.y + 12))

        self.draw_button("← Back", self.back_btn)

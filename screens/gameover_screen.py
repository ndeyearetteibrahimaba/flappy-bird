import pygame
from screens.base_screen import BaseScreen
from models.challenge import Challenge, CHALLENGE_DEFINITIONS


class GameOverScreen(BaseScreen):
    def __init__(self, screen, fonts, user, profile, score, pipes_passed):
        super().__init__(screen, fonts)
        self.user = user
        self.profile = profile
        self.score = score
        self.pipes_passed = pipes_passed
        self.is_new_best = score > profile.best_score
        self.rewards = []

        # Update profile
        profile.update_score(score)
        coins_earned = score * 2
        profile.add_coins(coins_earned)
        self.rewards.append(f"+{coins_earned} coins")

        # Update challenges
        challenge = Challenge(user.id)
        for key in ["pipes_10", "pipes_20"]:
            newly = challenge.update_progress(key, pipes_passed)
            if newly:
                defn = CHALLENGE_DEFINITIONS[key]
                if defn["reward_coins"]:
                    profile.add_coins(defn["reward_coins"])
                    self.rewards.append(f"Challenge! +{defn['reward_coins']} coins")
                if defn["reward_diamonds"]:
                    profile.add_diamonds(defn["reward_diamonds"])
                    self.rewards.append(f"Challenge! +{defn['reward_diamonds']} 💎")
        newly = challenge.update_progress("score_50", score)
        if newly:
            defn = CHALLENGE_DEFINITIONS["score_50"]
            profile.add_coins(defn["reward_coins"])
            profile.add_diamonds(defn["reward_diamonds"])
            self.rewards.append(f"Challenge! +{defn['reward_coins']} coins +{defn['reward_diamonds']} 💎")

        W, H = screen.get_width(), screen.get_height()
        cx = W // 2
        self.play_again_btn = pygame.Rect(cx - 120, H // 2 + 100, 240, 50)
        self.home_btn = pygame.Rect(cx - 120, H // 2 + 165, 240, 45)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.play_again_btn.collidepoint(event.pos):
                self.next_screen = "game"
            elif self.home_btn.collidepoint(event.pos):
                self.next_screen = "home"
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.next_screen = "game"
            elif event.key == pygame.K_ESCAPE:
                self.next_screen = "home"

    def draw(self):
        self.draw_bg_gradient((50, 10, 10), (80, 20, 20))
        W, H = self.screen.get_width(), self.screen.get_height()
        cx = W // 2

        self.draw_title("GAME OVER", H // 2 - 160, color=(255, 80, 80))

        score_txt = self.fonts["big"].render(str(self.score), True, (255, 220, 50))
        self.screen.blit(score_txt, score_txt.get_rect(center=(cx, H // 2 - 80)))

        if self.is_new_best:
            best_txt = self.fonts["medium"].render("🏆 NEW BEST!", True, (255, 215, 0))
            self.screen.blit(best_txt, best_txt.get_rect(center=(cx, H // 2 - 30)))

        best_line = self.fonts["small"].render(f"Best: {self.profile.best_score}", True, (180, 180, 180))
        self.screen.blit(best_line, best_line.get_rect(center=(cx, H // 2 + 10)))

        pipes_line = self.fonts["small"].render(f"Pipes passed: {self.pipes_passed}", True, (180, 180, 180))
        self.screen.blit(pipes_line, pipes_line.get_rect(center=(cx, H // 2 + 35)))

        y_off = H // 2 + 65
        for r in self.rewards[:3]:
            rt = self.fonts["small"].render(r, True, (100, 255, 100))
            self.screen.blit(rt, rt.get_rect(center=(cx, y_off)))
            y_off += 20

        self.draw_button("▶ Play Again", self.play_again_btn, color=(40, 160, 80), hover_color=(60, 200, 100))
        self.draw_button("🏠 Home", self.home_btn, color=(60, 60, 160), hover_color=(80, 80, 200))

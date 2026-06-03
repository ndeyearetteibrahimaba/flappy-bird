import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import pygame
from database.database import init_db
from models.profile import Profile
from models.shop import Shop
from screens.login_screen import LoginScreen
from screens.register_screen import RegisterScreen
from screens.home_screen import HomeScreen
from screens.game_screen import GameScreen
from screens.gameover_screen import GameOverScreen
from screens.profile_screen import ProfileScreen
from screens.challenge_screen import ChallengeScreen
from screens.shop_screen import ShopScreen

SCREEN_WIDTH = 480
SCREEN_HEIGHT = 680
FPS = 60


def load_fonts():
    pygame.font.init()
    try:
        # Try to use a system font
        font_name = pygame.font.match_font("arial,dejavu,freesans") or None
        title = pygame.font.Font(font_name, 42)
        big = pygame.font.Font(font_name, 72)
        medium = pygame.font.Font(font_name, 26)
        small = pygame.font.Font(font_name, 20)
        score = pygame.font.Font(font_name, 52)
    except Exception:
        title = pygame.font.SysFont("arial", 42, bold=True)
        big = pygame.font.SysFont("arial", 72, bold=True)
        medium = pygame.font.SysFont("arial", 26)
        small = pygame.font.SysFont("arial", 20)
        score = pygame.font.SysFont("arial", 52, bold=True)
    return {"title": title, "big": big, "medium": medium, "small": small, "score": score}


class App:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Flappy Bird")
        self.clock = pygame.time.Clock()
        self.fonts = load_fonts()
        init_db()

        self.user = None
        self.profile = None
        self.current_screen = LoginScreen(self.screen, self.fonts)

    def _get_skin(self):
        if self.user:
            shop = Shop(self.user.id)
            skins = shop.get_owned_skins()
            return skins[0] if skins else "default"
        return "default"

    def _get_theme(self):
        if self.user:
            shop = Shop(self.user.id)
            themes = shop.get_owned_themes()
            return themes[0] if themes else "default"
        return "default"

    def _transition(self, next_screen):
        if next_screen is None:
            return

        # Unpack tuple-based transitions
        if isinstance(next_screen, tuple):
            name = next_screen[0]
        else:
            name = next_screen

        if name == "login":
            self.user = None
            self.profile = None
            self.current_screen = LoginScreen(self.screen, self.fonts)

        elif name == "register":
            self.current_screen = RegisterScreen(self.screen, self.fonts)

        elif name == "home":
            if isinstance(next_screen, tuple):
                self.user = next_screen[1]
                self.profile = Profile(self.user.id)
            self.current_screen = HomeScreen(self.screen, self.fonts, self.user, self.profile)

        elif name == "game":
            skin = self._get_skin()
            theme = self._get_theme()
            self.current_screen = GameScreen(self.screen, self.fonts, self.user, self.profile, skin, theme)

        elif name == "gameover":
            score = next_screen[1] if isinstance(next_screen, tuple) else 0
            pipes = next_screen[2] if isinstance(next_screen, tuple) and len(next_screen) > 2 else 0
            self.current_screen = GameOverScreen(self.screen, self.fonts, self.user, self.profile, score, pipes)

        elif name == "profile":
            self.current_screen = ProfileScreen(self.screen, self.fonts, self.user, self.profile)

        elif name == "challenges":
            self.current_screen = ChallengeScreen(self.screen, self.fonts, self.user, self.profile)

        elif name == "shop":
            self.current_screen = ShopScreen(self.screen, self.fonts, self.user, self.profile)

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                self.current_screen.handle_event(event)

            self.current_screen.update()
            self.current_screen.draw()

            next_s = self.current_screen.next_screen
            if next_s is not None:
                self._transition(next_s)

            pygame.display.flip()
            self.clock.tick(FPS)


if __name__ == "__main__":
    App().run()

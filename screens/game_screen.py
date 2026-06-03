import pygame
from screens.base_screen import BaseScreen
from managers.game_manager import GameManager, GameState


class GameScreen(BaseScreen):
    def __init__(self, screen, fonts, user, profile, skin="default", theme="default"):
        super().__init__(screen, fonts)
        self.user = user
        self.profile = profile
        self.skin = skin
        self.theme = theme
        self.gm = GameManager(screen.get_width(), screen.get_height(), skin, theme)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP):
                if self.gm.state == GameState.GAME_OVER:
                    self._end_game()
                else:
                    self.gm.handle_jump()
            elif event.key == pygame.K_p:
                if self.gm.state == GameState.PLAYING:
                    self.gm.pause()
                elif self.gm.state == GameState.PAUSED:
                    self.gm.resume()
            elif event.key == pygame.K_ESCAPE:
                self._end_game()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.gm.state == GameState.GAME_OVER:
                self._end_game()
            else:
                self.gm.handle_jump()

    def _end_game(self):
        score = self.gm.get_score()
        pipes = self.gm.get_pipes_passed()
        self.next_screen = ("gameover", score, pipes)

    def update(self):
        self.gm.update()
        if self.gm.state == GameState.GAME_OVER:
            pass  # Wait for user input

    def draw(self):
        self.gm.draw(self.screen, self.fonts)

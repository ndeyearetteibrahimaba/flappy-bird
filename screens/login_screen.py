import pygame
from screens.base_screen import BaseScreen
from models.user import User


class LoginScreen(BaseScreen):
    def __init__(self, screen, fonts):
        super().__init__(screen, fonts)
        self.username = ""
        self.password = ""
        self.active_field = "username"
        self.error = ""
        W, H = screen.get_width(), screen.get_height()
        self.username_rect = pygame.Rect(W // 2 - 150, H // 2 - 60, 300, 40)
        self.password_rect = pygame.Rect(W // 2 - 150, H // 2 + 10, 300, 40)
        self.login_btn = pygame.Rect(W // 2 - 100, H // 2 + 80, 200, 45)
        self.register_btn = pygame.Rect(W // 2 - 100, H // 2 + 140, 200, 40)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.username_rect.collidepoint(event.pos):
                self.active_field = "username"
            elif self.password_rect.collidepoint(event.pos):
                self.active_field = "password"
            elif self.login_btn.collidepoint(event.pos):
                self._try_login()
            elif self.register_btn.collidepoint(event.pos):
                self.next_screen = "register"
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_TAB:
                self.active_field = "password" if self.active_field == "username" else "username"
            elif event.key == pygame.K_RETURN:
                self._try_login()
            elif event.key == pygame.K_BACKSPACE:
                if self.active_field == "username":
                    self.username = self.username[:-1]
                else:
                    self.password = self.password[:-1]
            else:
                ch = event.unicode
                if ch.isprintable():
                    if self.active_field == "username" and len(self.username) < 20:
                        self.username += ch
                    elif self.active_field == "password" and len(self.password) < 30:
                        self.password += ch

    def _try_login(self):
        self.error = ""
        if not self.username or not self.password:
            self.error = "Please fill all fields"
            return
        user = User.login(self.username, self.password)
        if user:
            self.next_screen = ("home", user)
        else:
            self.error = "Invalid username or password"

    def draw(self):
        self.draw_bg_gradient()
        self.draw_title("🐦 Flappy Bird", 80)
        sub = self.fonts["medium"].render("Login", True, (180, 180, 255))
        self.screen.blit(sub, sub.get_rect(center=(self.screen.get_width() // 2, 130)))

        self.draw_input("Username", self.username, self.username_rect, self.active_field == "username")
        pw_display = "*" * len(self.password)
        self.draw_input("Password", pw_display, self.password_rect, self.active_field == "password")

        self.draw_button("Login", self.login_btn, color=(60, 160, 60), hover_color=(80, 200, 80))
        self.draw_button("Register", self.register_btn, color=(100, 60, 160), hover_color=(130, 80, 200))

        if self.error:
            err = self.fonts["small"].render(self.error, True, (255, 80, 80))
            self.screen.blit(err, err.get_rect(center=(self.screen.get_width() // 2, self.password_rect.y - 30)))

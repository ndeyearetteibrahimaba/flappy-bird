import pygame
from screens.base_screen import BaseScreen
from models.user import User


class RegisterScreen(BaseScreen):
    def __init__(self, screen, fonts):
        super().__init__(screen, fonts)
        self.username = ""
        self.email = ""
        self.password = ""
        self.active_field = "username"
        self.error = ""
        self.success = ""
        W, H = screen.get_width(), screen.get_height()
        self.username_rect = pygame.Rect(W // 2 - 150, H // 2 - 90, 300, 40)
        self.email_rect = pygame.Rect(W // 2 - 150, H // 2 - 20, 300, 40)
        self.password_rect = pygame.Rect(W // 2 - 150, H // 2 + 50, 300, 40)
        self.register_btn = pygame.Rect(W // 2 - 100, H // 2 + 115, 200, 45)
        self.back_btn = pygame.Rect(W // 2 - 100, H // 2 + 175, 200, 40)

    def handle_event(self, event):
        fields = ["username", "email", "password"]
        if event.type == pygame.MOUSEBUTTONDOWN:
            for name, rect in [("username", self.username_rect), ("email", self.email_rect), ("password", self.password_rect)]:
                if rect.collidepoint(event.pos):
                    self.active_field = name
            if self.register_btn.collidepoint(event.pos):
                self._try_register()
            elif self.back_btn.collidepoint(event.pos):
                self.next_screen = "login"
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_TAB:
                idx = fields.index(self.active_field)
                self.active_field = fields[(idx + 1) % 3]
            elif event.key == pygame.K_RETURN:
                self._try_register()
            elif event.key == pygame.K_BACKSPACE:
                if self.active_field == "username":
                    self.username = self.username[:-1]
                elif self.active_field == "email":
                    self.email = self.email[:-1]
                else:
                    self.password = self.password[:-1]
            else:
                ch = event.unicode
                if ch.isprintable():
                    if self.active_field == "username" and len(self.username) < 20:
                        self.username += ch
                    elif self.active_field == "email" and len(self.email) < 50:
                        self.email += ch
                    elif self.active_field == "password" and len(self.password) < 30:
                        self.password += ch

    def _try_register(self):
        self.error = ""
        self.success = ""
        if not self.username or not self.email or not self.password:
            self.error = "Please fill all fields"
            return
        if "@" not in self.email:
            self.error = "Invalid email"
            return
        if len(self.password) < 4:
            self.error = "Password too short (min 4 chars)"
            return
        try:
            user = User.register(self.username, self.email, self.password)
            self.next_screen = ("home", user)
        except Exception as e:
            self.error = "Username or email already taken"

    def draw(self):
        self.draw_bg_gradient()
        self.draw_title("🐦 Flappy Bird", 60)
        sub = self.fonts["medium"].render("Create Account", True, (180, 180, 255))
        self.screen.blit(sub, sub.get_rect(center=(self.screen.get_width() // 2, 105)))

        self.draw_input("Username", self.username, self.username_rect, self.active_field == "username")
        self.draw_input("Email", self.email, self.email_rect, self.active_field == "email")
        pw_display = "*" * len(self.password)
        self.draw_input("Password", pw_display, self.password_rect, self.active_field == "password")

        self.draw_button("Register", self.register_btn, color=(60, 160, 60), hover_color=(80, 200, 80))
        self.draw_button("Back to Login", self.back_btn, color=(100, 60, 160), hover_color=(130, 80, 200))

        if self.error:
            err = self.fonts["small"].render(self.error, True, (255, 80, 80))
            self.screen.blit(err, err.get_rect(center=(self.screen.get_width() // 2, self.username_rect.y - 22)))
        if self.success:
            s = self.fonts["small"].render(self.success, True, (80, 255, 80))
            self.screen.blit(s, s.get_rect(center=(self.screen.get_width() // 2, self.username_rect.y - 22)))

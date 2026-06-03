import pygame


class BaseScreen:
    def __init__(self, screen, fonts):
        self.screen = screen
        self.fonts = fonts
        self.next_screen = None
        self.running = True

    def handle_event(self, event):
        pass

    def update(self):
        pass

    def draw(self):
        pass

    def draw_button(self, text, rect, color=(70, 130, 200), hover_color=(100, 160, 230),
                    text_color=(255, 255, 255), border_radius=10):
        mx, my = pygame.mouse.get_pos()
        hovered = rect.collidepoint(mx, my)
        c = hover_color if hovered else color
        pygame.draw.rect(self.screen, (0, 0, 0), rect.inflate(4, 4), border_radius=border_radius)
        pygame.draw.rect(self.screen, c, rect, border_radius=border_radius)
        t = self.fonts["small"].render(text, True, text_color)
        self.screen.blit(t, t.get_rect(center=rect.center))
        return hovered

    def draw_input(self, label, value, rect, active=False):
        label_surf = self.fonts["small"].render(label, True, (200, 200, 200))
        self.screen.blit(label_surf, (rect.x, rect.y - 22))
        bg = (50, 50, 70) if not active else (70, 70, 100)
        border = (100, 150, 255) if active else (80, 80, 100)
        pygame.draw.rect(self.screen, bg, rect, border_radius=6)
        pygame.draw.rect(self.screen, border, rect, 2, border_radius=6)
        display = value if value else ""
        t = self.fonts["small"].render(display, True, (255, 255, 255))
        self.screen.blit(t, (rect.x + 10, rect.y + rect.height // 2 - t.get_height() // 2))

    def draw_title(self, text, y=40, color=(255, 220, 50)):
        t = self.fonts["title"].render(text, True, color)
        shadow = self.fonts["title"].render(text, True, (0, 0, 0))
        cx = self.screen.get_width() // 2
        self.screen.blit(shadow, shadow.get_rect(center=(cx + 3, y + 3)))
        self.screen.blit(t, t.get_rect(center=(cx, y)))

    def draw_bg_gradient(self, top=(20, 20, 50), bottom=(40, 40, 80)):
        h = self.screen.get_height()
        w = self.screen.get_width()
        for y in range(h):
            ratio = y / h
            r = int(top[0] + (bottom[0] - top[0]) * ratio)
            g = int(top[1] + (bottom[1] - top[1]) * ratio)
            b = int(top[2] + (bottom[2] - top[2]) * ratio)
            pygame.draw.line(self.screen, (r, g, b), (0, y), (w, y))

import pygame
from screens.base_screen import BaseScreen
from models.shop import Shop


class ShopScreen(BaseScreen):
    def __init__(self, screen, fonts, user, profile):
        super().__init__(screen, fonts)
        self.user = user
        self.profile = profile
        self.shop = Shop(user.id)
        self.items = self.shop.get_items()
        self.message = ""
        self.message_timer = 0
        self.scroll_y = 0
        W, H = screen.get_width(), screen.get_height()
        self.back_btn = pygame.Rect(W // 2 - 80, H - 60, 160, 40)
        self.item_rects = []
        self._build_rects(W)

    def _build_rects(self, W):
        cx = W // 2
        self.item_rects = []
        for i in range(len(self.items)):
            y = 120 + i * 95
            self.item_rects.append(pygame.Rect(cx - 220, y, 440, 82))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.back_btn.collidepoint(event.pos):
                self.next_screen = "home"
                return
            for i, rect in enumerate(self.item_rects):
                buy_rect = pygame.Rect(rect.right - 105, rect.y + 25, 95, 32)
                adjusted = buy_rect.move(0, -self.scroll_y)
                if adjusted.collidepoint(event.pos):
                    self._buy(i)
            if event.button == 4:
                self.scroll_y = max(0, self.scroll_y - 30)
            elif event.button == 5:
                self.scroll_y = min(self.scroll_y + 30, max(0, len(self.items) * 95 - 300))
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.next_screen = "home"

    def _buy(self, idx):
        item = self.items[idx]
        if item["owned"]:
            self.message = "Already owned!"
        else:
            success, msg = self.shop.purchase(item["id"], self.profile)
            if success:
                self.message = f"Bought {item['name']}!"
                self.items = self.shop.get_items()
            else:
                self.message = msg
        self.message_timer = 120

    def update(self):
        if self.message_timer > 0:
            self.message_timer -= 1

    def draw(self):
        self.draw_bg_gradient()
        self.draw_title("🛒 Shop", 45)
        W, H = self.screen.get_width(), self.screen.get_height()
        cx = W // 2

        stats = self.fonts["small"].render(
            f"💰 {self.profile.coins}   💎 {self.profile.diamonds}", True, (255, 220, 100)
        )
        self.screen.blit(stats, stats.get_rect(center=(cx, 85)))

        # Clip rendering area
        clip = pygame.Rect(0, 110, W, H - 180)
        self.screen.set_clip(clip)

        for i, item in enumerate(self.items):
            rect = self.item_rects[i].move(0, -self.scroll_y)
            if rect.bottom < 110 or rect.top > H - 180:
                continue

            bg = (20, 60, 20) if item["owned"] else (30, 30, 60)
            border = (60, 200, 60) if item["owned"] else (80, 80, 150)
            pygame.draw.rect(self.screen, bg, rect, border_radius=10)
            pygame.draw.rect(self.screen, border, rect, 2, border_radius=10)

            type_colors = {"skin": (255, 180, 50), "theme": (100, 180, 255), "bonus": (200, 100, 255)}
            tc = type_colors.get(item["item_type"], (200, 200, 200))
            type_lbl = self.fonts["small"].render(f"[{item['item_type'].upper()}]", True, tc)
            self.screen.blit(type_lbl, (rect.x + 10, rect.y + 8))

            name = self.fonts["medium"].render(item["name"], True, (255, 255, 255))
            self.screen.blit(name, (rect.x + 10, rect.y + 30))

            desc = self.fonts["small"].render(item["description"], True, (150, 150, 180))
            self.screen.blit(desc, (rect.x + 10, rect.y + 58))

            if item["owned"]:
                owned_lbl = self.fonts["small"].render("Owned ✓", True, (100, 255, 100))
                self.screen.blit(owned_lbl, (rect.right - owned_lbl.get_width() - 10, rect.y + 30))
            else:
                buy_rect = pygame.Rect(rect.right - 105, rect.y + 25, 95, 32)
                if item["price_diamonds"] > 0:
                    price = f"💎 {item['price_diamonds']}"
                    pc = (100, 180, 255)
                else:
                    price = f"💰 {item['price_coins']}"
                    pc = (255, 200, 50)
                mx, my = pygame.mouse.get_pos()
                hov = buy_rect.collidepoint(mx, my)
                pygame.draw.rect(self.screen, (80, 40, 0) if hov else (60, 30, 0), buy_rect, border_radius=6)
                pt = self.fonts["small"].render(price, True, pc)
                self.screen.blit(pt, pt.get_rect(center=buy_rect.center))

        self.screen.set_clip(None)

        if self.message and self.message_timer > 0:
            alpha = min(255, self.message_timer * 4)
            msg_surf = self.fonts["medium"].render(self.message, True, (100, 255, 100))
            self.screen.blit(msg_surf, msg_surf.get_rect(center=(cx, H - 90)))

        self.draw_button("← Back", self.back_btn)

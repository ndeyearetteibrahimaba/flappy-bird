class ScoreManager:
    def __init__(self):
        self.score = 0
        self.pipes_passed = 0

    def reset(self):
        self.score = 0
        self.pipes_passed = 0

    def add_point(self, multiplier=1):
        self.score += multiplier
        self.pipes_passed += 1

    def get_score(self):
        return self.score

    def get_pipes_passed(self):
        return self.pipes_passed

    def draw(self, screen, font):
        text = font.render(str(self.score), True, (255, 255, 255))
        shadow = font.render(str(self.score), True, (0, 0, 0))
        x = screen.get_width() // 2 - text.get_width() // 2
        screen.blit(shadow, (x + 2, 22))
        screen.blit(text, (x, 20))

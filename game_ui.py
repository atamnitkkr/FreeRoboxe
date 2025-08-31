import pygame

class Button:
    def __init__(self, text, x, y, w, h, color, font, screen, text_color=(255,255,255)):
        self.text = text
        self.rect = pygame.Rect(x, y, w, h)
        self.color = color
        self.font = font
        self.screen = screen
        self.text_color = text_color
        self.hovered = False

    def draw(self):
        draw_color = tuple(min(255, c + 40) if self.hovered else c for c in self.color)
        pygame.draw.rect(self.screen, draw_color, self.rect, border_radius=18)
        pygame.draw.rect(self.screen, (255,255,255), self.rect, 2, border_radius=18)
        txt = self.font.render(str(self.text), True, self.text_color)
        txt_rect = txt.get_rect(center=self.rect.center)
        self.screen.blit(txt, txt_rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

    def check_hover(self, mouse_pos):
        self.hovered = self.rect.collidepoint(mouse_pos)

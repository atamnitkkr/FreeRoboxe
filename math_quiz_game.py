import pygame
import random
import sys
import time
from game_ui import Button
from question import Question

class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        self.WIDTH, self.HEIGHT = 700, 500
        self.WHITE = (255, 255, 255)
        self.BLACK = (0, 0, 0)
        self.GREEN = (0, 200, 0)
        self.RED = (200, 0, 0)
        self.BLUE = (0, 0, 200)
        self.YELLOW = (255, 255, 0)
        self.BG_COLOR = (135, 206, 250)
        self.STAR_COLOR = (255, 223, 0)
        self.FONT = pygame.font.SysFont('Comic Sans MS', 48)
        self.SMALL_FONT = pygame.font.SysFont('Comic Sans MS', 32)
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Creative Math Quiz Game!")
        self.score = 0
        self.question_num = 1
        self.level = 1
        self.total_questions = 10
        self.time_limit = 10
        self.bonus_round = False
        self.show_stars = 0
        self.bonus_text = ""
        self.running = True
        self.feedback = ""
        self.timer_start = time.time()
        self.current_question = Question(self.level)
        try:
            self.correct_sound = pygame.mixer.Sound(pygame.mixer.Sound.get_init() and pygame.mixer.Sound(pygame.mixer.Sound.get_init()))
        except:
            self.correct_sound = None
        try:
            self.wrong_sound = pygame.mixer.Sound(pygame.mixer.Sound.get_init() and pygame.mixer.Sound(pygame.mixer.Sound.get_init()))
        except:
            self.wrong_sound = None

    def draw_background(self):
        self.screen.fill(self.BG_COLOR)
        for i in range(3):
            pygame.draw.ellipse(self.screen, self.WHITE, (100 + i*180, 30, 120, 60))
        pygame.draw.circle(self.screen, self.YELLOW, (self.WIDTH-80, 80), 40)

    def draw_progress_bar(self):
        bar_x, bar_y, bar_w, bar_h = 100, 80, 500, 20
        pygame.draw.rect(self.screen, self.BLACK, (bar_x, bar_y, bar_w, bar_h), 2)
        fill_w = int(bar_w * ((self.question_num-1) / self.total_questions))
        pygame.draw.rect(self.screen, self.GREEN, (bar_x, bar_y, fill_w, bar_h))

    def draw_stars(self, num):
        for i in range(num):
            pygame.draw.polygon(self.screen, self.STAR_COLOR, [
                (self.WIDTH//2-40 + i*40, 360), (self.WIDTH//2-30 + i*40, 380), (self.WIDTH//2-50 + i*40, 380)
            ])

    def play_sound(self, sound):
        if sound:
            try:
                sound.play()
            except:
                pass

    def run(self):
        while self.running:
            self.draw_background()
            self.draw_progress_bar()
            # Draw question (centered, larger)
            q_text = self.FONT.render(f"Q{self.question_num}: {self.current_question.question}", True, (40,40,90))
            q_rect = q_text.get_rect(center=(self.WIDTH//2, 120))
            pygame.draw.rect(self.screen, self.WHITE, (self.WIDTH//2-220, 80, 440, 80), border_radius=20)
            self.screen.blit(q_text, q_rect)
            # Draw choices with hover effect
            buttons = []
            mouse_pos = pygame.mouse.get_pos()
            for i, choice in enumerate(self.current_question.choices):
                btn_x = self.WIDTH//2 - 120
                btn_y = 200 + i*75
                btn = Button(choice, btn_x, btn_y, 240, 60, self.BLUE, self.SMALL_FONT, self.screen, self.WHITE)
                btn.check_hover(mouse_pos)
                btn.draw()
                buttons.append((btn, choice))
            # Draw score and level in boxes
            pygame.draw.rect(self.screen, self.WHITE, (self.WIDTH-200, 20, 80, 40), border_radius=12)
            score_text = self.SMALL_FONT.render(f"Score: {self.score}", True, self.GREEN)
            self.screen.blit(score_text, (self.WIDTH-195, 25))
            pygame.draw.rect(self.screen, self.WHITE, (self.WIDTH//2-70, 20, 80, 40), border_radius=12)
            level_text = self.SMALL_FONT.render(f"Level: {self.level}", True, self.BLUE)
            self.screen.blit(level_text, (self.WIDTH//2-65, 25))
            # Draw timer in a box
            pygame.draw.rect(self.screen, self.WHITE, (120, 20, 80, 40), border_radius=12)
            time_left = max(0, int(self.time_limit - (time.time() - self.timer_start)))
            timer_text = self.SMALL_FONT.render(f"Time: {time_left}s", True, self.RED if time_left <= 3 else (120,0,0))
            self.screen.blit(timer_text, (125, 25))
            # Draw feedback
            if self.feedback:
                fb_color = self.GREEN if self.feedback.startswith("Correct") else self.RED
                fb_text = self.SMALL_FONT.render(self.feedback, True, fb_color)
                fb_rect = fb_text.get_rect(center=(self.WIDTH//2, 400))
                self.screen.blit(fb_text, fb_rect)
            # Animated stars for correct answer
            if self.show_stars:
                self.draw_stars(self.show_stars)
            if self.bonus_text:
                b_text = self.SMALL_FONT.render(self.bonus_text, True, self.YELLOW)
                b_rect = b_text.get_rect(center=(self.WIDTH//2, 450))
                self.screen.blit(b_text, b_rect)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    break
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    for btn, val in buttons:
                        if btn.is_clicked(pos):
                            if val == self.current_question.answer:
                                self.score += 1
                                self.feedback = "Correct!"
                                self.play_sound(self.correct_sound)
                                self.show_stars = 3
                                if self.bonus_round:
                                    self.score += 1
                                    self.bonus_text = "Bonus! Extra point!"
                                else:
                                    self.bonus_text = ""
                            else:
                                self.feedback = f"Wrong! Answer: {self.current_question.answer}"
                                self.play_sound(self.wrong_sound)
                                self.show_stars = 0
                                self.bonus_text = ""
                            pygame.display.update()
                            pygame.time.wait(1000)
                            self.question_num += 1
                            if self.question_num > self.total_questions:
                                self.running = False
                            else:
                                self.bonus_round = (self.question_num % 5 == 0)
                                if self.question_num % 5 == 0:
                                    self.level += 1
                                self.current_question = Question(self.level, self.bonus_round)
                                self.feedback = ""
                                self.show_stars = 0
                                self.bonus_text = "Bonus Round!" if self.bonus_round else ""
                                self.timer_start = time.time()
            # Timer runs out
            if time_left == 0:
                self.feedback = f"Time's up! Answer: {self.current_question.answer}"
                self.play_sound(self.wrong_sound)
                pygame.display.update()
                pygame.time.wait(1000)
                self.question_num += 1
                if self.question_num > self.total_questions:
                    self.running = False
                else:
                    self.bonus_round = (self.question_num % 5 == 0)
                    if self.question_num % 5 == 0:
                        self.level += 1
                    self.current_question = Question(self.level, self.bonus_round)
                    self.feedback = ""
                    self.show_stars = 0
                    self.bonus_text = "Bonus Round!" if self.bonus_round else ""
                    self.timer_start = time.time()
            pygame.display.update()
        # End screen
        self.draw_background()
        end_text = self.FONT.render(f"Game Over! Score: {self.score}/{self.total_questions}", True, self.BLACK)
        end_rect = end_text.get_rect(center=(self.WIDTH//2, self.HEIGHT//2))
        pygame.draw.rect(self.screen, self.WHITE, (self.WIDTH//2-220, self.HEIGHT//2-60, 440, 120), border_radius=20)
        self.screen.blit(end_text, end_rect)
        if self.score > self.total_questions // 2:
            self.draw_stars(3)
        pygame.display.update()
        pygame.time.wait(4000)
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()

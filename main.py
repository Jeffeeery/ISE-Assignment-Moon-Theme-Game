# =============================================================================
#  SELENOVA — Main Entry Point
#  CT029-3-2 Imaging and Special Effects | APU Group Assignment 2026
# =============================================================================

import pygame
import sys

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
SCREEN_WIDTH  = 1280
SCREEN_HEIGHT = 720
FPS           = 60
TITLE         = "Selenova — Moon Colony RPG"

# Game States
STATE_MENU    = "menu"
STATE_HOME    = "home"
STATE_DUNGEON = "dungeon"
STATE_QUIT    = "quit"

# ---------------------------------------------------------------------------
# Game Class
# ---------------------------------------------------------------------------
class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock  = pygame.time.Clock()
        self.state  = STATE_MENU
        self.running = True

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0  # delta time in seconds
            self._handle_events()
            self._update(dt)
            self._draw()
        pygame.quit()
        sys.exit()

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            # TODO: Pass events to active state handler

    def _update(self, dt):
        if self.state == STATE_MENU:
            pass  # TODO: update main menu
        elif self.state == STATE_HOME:
            pass  # TODO: update home base
        elif self.state == STATE_DUNGEON:
            pass  # TODO: update dungeon

    def _draw(self):
        self.screen.fill((10, 5, 20))  # deep space black-blue
        if self.state == STATE_MENU:
            self._draw_menu()
        pygame.display.flip()

    def _draw_menu(self):
        font  = pygame.font.SysFont(None, 72)
        small = pygame.font.SysFont(None, 36)
        title_surf = font.render("SELENOVA", True, (200, 180, 255))
        sub_surf   = small.render("Press ENTER to Start", True, (150, 140, 200))
        self.screen.blit(title_surf, title_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40)))
        self.screen.blit(sub_surf,   sub_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30)))

    def change_state(self, new_state):
        print(f"[State] {self.state} → {new_state}")
        self.state = new_state


# ---------------------------------------------------------------------------
# Entry
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    game = Game()
    game.run()

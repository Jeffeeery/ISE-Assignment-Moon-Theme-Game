# =============================================================================
#  UI — HUD, Barter Menu, Inventory, HP Bars
# =============================================================================

import pygame

pygame.font.init()
FONT_SM = pygame.font.SysFont(None, 24)
FONT_MD = pygame.font.SysFont(None, 32)
FONT_LG = pygame.font.SysFont(None, 48)

# Colours
COL_HUD_BG   = (20,  15,  40,  180)
COL_HP_RED   = (200, 40,  40)
COL_HP_GREEN = (40,  200, 80)
COL_EXP_BLUE = (40,  120, 220)
COL_WHITE    = (240, 240, 255)
COL_GOLD     = (255, 210, 60)


# ---------------------------------------------------------------------------
# HUD — always visible during gameplay
# ---------------------------------------------------------------------------
class HUD:
    def draw(self, screen: pygame.Surface, player):
        # ── HP Bar ─────────────────────────────────────────────────────────
        self._draw_bar(screen, 20, 20, 200, 18, player.hp, player.max_hp, COL_HP_GREEN, "HP")
        # ── EXP Bar ────────────────────────────────────────────────────────
        self._draw_bar(screen, 20, 46, 200, 12, player.exp, player.exp_to_next, COL_EXP_BLUE, "EXP")
        # ── Level ──────────────────────────────────────────────────────────
        lv_surf = FONT_MD.render(f"Lv.{player.level}", True, COL_GOLD)
        screen.blit(lv_surf, (228, 20))
        # ── Equipped weapon ────────────────────────────────────────────────
        if player.equipped:
            eq_surf = FONT_SM.render(f"[{player.equipped}]", True, COL_WHITE)
            screen.blit(eq_surf, (20, 66))

    def _draw_bar(self, screen, x, y, w, h, val, max_val, color, label):
        ratio = max(0, min(1, val / max_val)) if max_val > 0 else 0
        pygame.draw.rect(screen, (50, 50, 70),  (x, y, w, h))
        pygame.draw.rect(screen, color,          (x, y, int(w * ratio), h))
        pygame.draw.rect(screen, COL_WHITE,      (x, y, w, h), 1)
        lbl = FONT_SM.render(f"{label}  {val}/{max_val}", True, COL_WHITE)
        screen.blit(lbl, (x + 4, y + 1))


# ---------------------------------------------------------------------------
# Notification Banner (temporary on-screen messages)
# ---------------------------------------------------------------------------
class Notification:
    def __init__(self):
        self.message  = ""
        self.timer    = 0.0
        self.color    = COL_WHITE

    def show(self, msg: str, duration: float = 2.0, color=COL_WHITE):
        self.message = msg
        self.timer   = duration
        self.color   = color

    def update(self, dt: float):
        if self.timer > 0:
            self.timer -= dt

    def draw(self, screen: pygame.Surface):
        if self.timer > 0:
            surf = FONT_LG.render(self.message, True, self.color)
            rect = surf.get_rect(center=(screen.get_width() // 2, 100))
            screen.blit(surf, rect)

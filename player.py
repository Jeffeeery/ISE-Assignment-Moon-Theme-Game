# =============================================================================
#  Player — Kael
#  Handles movement, stats, inventory, and level-up unlocks
# =============================================================================

import pygame

class Player:
    def __init__(self, x: int, y: int):
        self.x     = x
        self.y     = y
        self.speed = 180  # pixels per second

        # ── Stats ──────────────────────────────────────────────────────────
        self.level  = 0
        self.exp    = 0
        self.exp_to_next = 100
        self.hp     = 100
        self.max_hp = 100
        self.atk    = 10
        self.defense = 5

        # ── Inventory ──────────────────────────────────────────────────────
        self.inventory  = {}   # { item_name: quantity }
        self.equipped   = None # currently equipped weapon
        self.monsters   = []   # caught monster instances

        # ── Unlock Flags ───────────────────────────────────────────────────
        self.can_craft   = False   # Lv.1
        self.can_dungeon = False   # Lv.2
        self.can_ranch   = False   # Lv.3
        self.can_breed   = False   # Lv.4
        self.can_deploy  = False   # Lv.5

        # ── Sprite (placeholder) ───────────────────────────────────────────
        self.rect   = pygame.Rect(x, y, 32, 32)
        self.color  = (100, 200, 255)  # placeholder colour

    # -----------------------------------------------------------------------
    def move(self, dx: float, dy: float, dt: float):
        """Move player by direction vector, scaled by speed and delta time."""
        self.x += dx * self.speed * dt
        self.y += dy * self.speed * dt
        self.rect.topleft = (int(self.x), int(self.y))

    # -----------------------------------------------------------------------
    def gain_exp(self, amount: int):
        """Add EXP and trigger level-up if threshold reached."""
        self.exp += amount
        while self.exp >= self.exp_to_next:
            self.exp -= self.exp_to_next
            self._level_up()

    def _level_up(self):
        self.level += 1
        self.exp_to_next = int(self.exp_to_next * 1.5)
        self.max_hp += 20
        self.hp = self.max_hp
        self.atk += 5
        self.defense += 2
        self._apply_unlocks()
        print(f"[Player] Level Up! → Lv.{self.level}")

    def _apply_unlocks(self):
        if self.level >= 1: self.can_craft   = True
        if self.level >= 2: self.can_dungeon = True
        if self.level >= 3: self.can_ranch   = True
        if self.level >= 4: self.can_breed   = True
        if self.level >= 5: self.can_deploy  = True

    # -----------------------------------------------------------------------
    def add_item(self, item: str, qty: int = 1):
        self.inventory[item] = self.inventory.get(item, 0) + qty

    def remove_item(self, item: str, qty: int = 1) -> bool:
        if self.inventory.get(item, 0) >= qty:
            self.inventory[item] -= qty
            if self.inventory[item] == 0:
                del self.inventory[item]
            return True
        return False

    # -----------------------------------------------------------------------
    def draw(self, screen: pygame.Surface):
        pygame.draw.rect(screen, self.color, self.rect)

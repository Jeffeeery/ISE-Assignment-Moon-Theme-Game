# =============================================================================
#  Monster System
#  Monster data | Monster entity | Breeding rules
# =============================================================================

import pygame
import random

# ---------------------------------------------------------------------------
# Monster Data Table
# ---------------------------------------------------------------------------
MONSTER_DATA = {
    # ── Floor 1 ──────────────────────────────────────────────────────────
    "Crater Sprite": {"hp": 40,  "atk": 8,  "defense": 2,  "speed": 120, "exp": 20, "color": (100, 200, 120), "catchable": True},
    "Moon Slug":     {"hp": 60,  "atk": 5,  "defense": 5,  "speed": 60,  "exp": 15, "color": (180, 180, 220), "catchable": True},
    "Crystal Golem": {"hp": 300, "atk": 20, "defense": 15, "speed": 40,  "exp": 150,"color": (80,  210, 255), "catchable": False},
    # ── Floor 2 ──────────────────────────────────────────────────────────
    "Frost Wolf":    {"hp": 80,  "atk": 15, "defense": 6,  "speed": 150, "exp": 40, "color": (160, 220, 255), "catchable": True},
    "Ice Phantom":   {"hp": 50,  "atk": 18, "defense": 3,  "speed": 180, "exp": 45, "color": (200, 240, 255), "catchable": True},
    "Blizzard Titan":{"hp": 500, "atk": 30, "defense": 20, "speed": 30,  "exp": 300,"color": (220, 245, 255), "catchable": False},
    # ── Floor 3 ──────────────────────────────────────────────────────────
    "Magma Crab":    {"hp": 100, "atk": 20, "defense": 12, "speed": 80,  "exp": 60, "color": (255, 100, 40),  "catchable": True},
    "Ember Drake":   {"hp": 90,  "atk": 25, "defense": 8,  "speed": 130, "exp": 70, "color": (255, 60,  20),  "catchable": True},
    "Void Serpent":  {"hp": 800, "atk": 45, "defense": 25, "speed": 100, "exp": 600,"color": (80,  0,   120), "catchable": False},
}

# ---------------------------------------------------------------------------
# Breeding Combinations
# ---------------------------------------------------------------------------
BREED_TABLE = {
    frozenset({"Crater Sprite", "Moon Slug"}):  "Lunar Wisp",
    frozenset({"Frost Wolf",    "Ice Phantom"}): "Glacial Hound",
    frozenset({"Magma Crab",    "Ember Drake"}): "Inferno Titan",
    frozenset({"Crater Sprite", "Frost Wolf"}):  "Storm Sprite",
}

def breed(monster_a: str, monster_b: str) -> str | None:
    """Return offspring name from two parent species, or None if no recipe."""
    key = frozenset({monster_a, monster_b})
    return BREED_TABLE.get(key)


# ---------------------------------------------------------------------------
# Monster Entity
# ---------------------------------------------------------------------------
class Monster:
    def __init__(self, name: str, x: int, y: int, is_boss: bool = False):
        data = MONSTER_DATA.get(name, MONSTER_DATA["Crater Sprite"])
        self.name     = name
        self.is_boss  = is_boss
        self.max_hp   = data["hp"] * (3 if is_boss else 1)
        self.hp       = self.max_hp
        self.atk      = data["atk"]
        self.defense  = data["defense"]
        self.speed    = data["speed"]
        self.exp      = data["exp"]
        self.color    = data["color"]
        self.catchable = data["catchable"]
        self.size     = 48 if is_boss else 32
        self.rect     = pygame.Rect(x, y, self.size, self.size)
        self.attack_timer = random.uniform(1.0, 3.0)

    def update(self, dt: float, player):
        """Simple chase-and-attack AI."""
        # Move toward player
        dx = player.rect.centerx - self.rect.centerx
        dy = player.rect.centery - self.rect.centery
        dist = max(1, (dx**2 + dy**2) ** 0.5)
        self.rect.x += int(dx / dist * self.speed * dt)
        self.rect.y += int(dy / dist * self.speed * dt)
        # Attack tick
        self.attack_timer -= dt
        if self.attack_timer <= 0 and self.rect.colliderect(player.rect):
            damage = max(1, self.atk - player.defense)
            player.hp -= damage
            self.attack_timer = random.uniform(1.5, 3.0)

    def draw(self, screen: pygame.Surface):
        pygame.draw.rect(screen, self.color, self.rect)
        # HP bar
        bar_w = self.size
        ratio = self.hp / self.max_hp
        pygame.draw.rect(screen, (80, 0, 0),   (self.rect.x, self.rect.y - 8, bar_w, 5))
        pygame.draw.rect(screen, (0, 220, 80),  (self.rect.x, self.rect.y - 8, int(bar_w * ratio), 5))

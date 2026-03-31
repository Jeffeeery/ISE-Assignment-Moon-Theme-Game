# =============================================================================
#  Dungeon — The Crater Abyss
#  Multi-floor combat zone: fight, catch, and defeat bosses
# =============================================================================

import pygame
import random
from monsters import Monster, MONSTER_DATA

# ---------------------------------------------------------------------------
# Floor Definitions
# ---------------------------------------------------------------------------
FLOORS = {
    1: {
        "name":    "Glowing Crystal Caves",
        "bg_color": (15, 10, 40),
        "enemies": ["Crater Sprite", "Moon Slug"],
        "boss":    "Crystal Golem",
        "waves":   3,
    },
    2: {
        "name":    "Frozen Dark Zone",
        "bg_color": (10, 20, 50),
        "enemies": ["Frost Wolf", "Ice Phantom"],
        "boss":    "Blizzard Titan",
        "waves":   4,
    },
    3: {
        "name":    "Core Lava Vents",
        "bg_color": (40, 10, 5),
        "enemies": ["Magma Crab", "Ember Drake"],
        "boss":    "Void Serpent",
        "waves":   5,
    },
}

# ---------------------------------------------------------------------------
# Dungeon Scene
# ---------------------------------------------------------------------------
class Dungeon:
    def __init__(self, floor_num: int = 1):
        self.floor_num   = floor_num
        self.floor_data  = FLOORS.get(floor_num, FLOORS[1])
        self.enemies     = []
        self.wave        = 0
        self.boss_spawned = False
        self.complete    = False
        self._spawn_wave()

    # -----------------------------------------------------------------------
    def _spawn_wave(self):
        self.wave += 1
        total_waves = self.floor_data["waves"]
        if self.wave > total_waves and not self.boss_spawned:
            self._spawn_boss()
            return
        enemy_names = self.floor_data["enemies"]
        count = random.randint(2, 4)
        for _ in range(count):
            name = random.choice(enemy_names)
            x    = random.randint(400, 1100)
            y    = random.randint(150, 550)
            self.enemies.append(Monster(name, x, y))
        print(f"[Dungeon] Floor {self.floor_num} — Wave {self.wave}/{total_waves}")

    def _spawn_boss(self):
        boss_name = self.floor_data["boss"]
        self.enemies.append(Monster(boss_name, 800, 350, is_boss=True))
        self.boss_spawned = True
        print(f"[Dungeon] BOSS spawned: {boss_name}")

    # -----------------------------------------------------------------------
    def update(self, dt: float, player):
        for enemy in self.enemies[:]:
            enemy.update(dt, player)
            if enemy.hp <= 0:
                self.enemies.remove(enemy)
        # Advance wave when all enemies cleared
        if not self.enemies:
            if self.boss_spawned:
                self.complete = True
                print("[Dungeon] Floor cleared!")
            else:
                self._spawn_wave()

    def draw(self, screen: pygame.Surface):
        screen.fill(self.floor_data["bg_color"])
        for enemy in self.enemies:
            enemy.draw(screen)

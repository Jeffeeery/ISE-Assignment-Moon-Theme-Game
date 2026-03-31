# =============================================================================
#  Home Base — Selenova Colony
#  Farm grid | Crafting station | Monster Ranch | Breeding Pen | Barter Market
# =============================================================================

import pygame

# ---------------------------------------------------------------------------
# Crop Data
# ---------------------------------------------------------------------------
CROPS = {
    "Moon Wheat":      {"grow_time": 10, "value": 5,  "color": (230, 220, 100)},
    "Crystal Berry":   {"grow_time": 20, "value": 12, "color": (100, 200, 255)},
    "Void Mushroom":   {"grow_time": 35, "value": 25, "color": (160, 60,  220)},
}

# ---------------------------------------------------------------------------
# Farm Plot
# ---------------------------------------------------------------------------
class FarmPlot:
    EMPTY    = "empty"
    PLANTED  = "planted"
    GROWING  = "growing"
    READY    = "ready"

    def __init__(self, x: int, y: int):
        self.rect   = pygame.Rect(x, y, 40, 40)
        self.state  = self.EMPTY
        self.crop   = None
        self.timer  = 0.0

    def plant(self, crop_name: str):
        if self.state == self.EMPTY and crop_name in CROPS:
            self.crop  = crop_name
            self.state = self.PLANTED
            self.timer = 0.0

    def water(self):
        """Watering speeds up growth timer."""
        if self.state in (self.PLANTED, self.GROWING):
            self.timer += 5.0

    def update(self, dt: float):
        if self.state in (self.PLANTED, self.GROWING):
            self.timer += dt
            grow_time = CROPS[self.crop]["grow_time"]
            if self.timer >= grow_time * 0.5:
                self.state = self.GROWING
            if self.timer >= grow_time:
                self.state = self.READY

    def harvest(self) -> str | None:
        """Returns crop name if ready, resets plot."""
        if self.state == self.READY:
            name = self.crop
            self.crop  = None
            self.state = self.EMPTY
            self.timer = 0.0
            return name
        return None

    def draw(self, screen: pygame.Surface):
        colours = {
            self.EMPTY:   (60,  40,  20),
            self.PLANTED: (80,  60,  30),
            self.GROWING: (50, 130,  50),
            self.READY:   CROPS[self.crop]["color"] if self.crop else (255, 255, 0),
        }
        pygame.draw.rect(screen, colours[self.state], self.rect)
        pygame.draw.rect(screen, (30, 20, 10), self.rect, 2)  # border


# ---------------------------------------------------------------------------
# Crafting Station
# ---------------------------------------------------------------------------
RECIPES = {
    "Basic Sword":  {"Moon Wheat": 3, "Iron Shard": 2},
    "Lunar Shield": {"Moon Wheat": 5, "Iron Shard": 3},
    "Lunar Trap":   {"Crystal Berry": 2, "Iron Shard": 4},
    "Health Potion":{"Crystal Berry": 3, "Void Mushroom": 1},
}

class CraftingStation:
    def craft(self, item: str, inventory: dict) -> bool:
        recipe = RECIPES.get(item)
        if not recipe:
            return False
        # Check ingredients
        for ingredient, qty in recipe.items():
            if inventory.get(ingredient, 0) < qty:
                print(f"[Craft] Not enough {ingredient}")
                return False
        # Deduct ingredients
        for ingredient, qty in recipe.items():
            inventory[ingredient] -= qty
        inventory[item] = inventory.get(item, 0) + 1
        print(f"[Craft] Crafted {item}!")
        return True


# ---------------------------------------------------------------------------
# Barter Market  (NPC Mira)
# ---------------------------------------------------------------------------
BARTER_TABLE = {
    # Give → Receive
    ("Moon Wheat",    5): ("Iron Shard",     2),
    ("Crystal Berry", 3): ("Rare Seed",      1),
    ("Void Mushroom",  2): ("Mystic Crystal", 1),
}

class BarterMarket:
    def trade(self, give_item: str, give_qty: int, inventory: dict) -> bool:
        key = (give_item, give_qty)
        if key not in BARTER_TABLE:
            print("[Barter] No deal available.")
            return False
        if inventory.get(give_item, 0) < give_qty:
            print("[Barter] Not enough items.")
            return False
        receive_item, receive_qty = BARTER_TABLE[key]
        inventory[give_item]   -= give_qty
        inventory[receive_item] = inventory.get(receive_item, 0) + receive_qty
        print(f"[Barter] Traded {give_qty}x {give_item} → {receive_qty}x {receive_item}")
        return True


# ---------------------------------------------------------------------------
# HomeBase Scene (stub)
# ---------------------------------------------------------------------------
class HomeBase:
    def __init__(self):
        self.plots   = [FarmPlot(100 + i * 50, 200) for i in range(8)]
        self.crafting = CraftingStation()
        self.market   = BarterMarket()

    def update(self, dt: float):
        for plot in self.plots:
            plot.update(dt)

    def draw(self, screen: pygame.Surface):
        for plot in self.plots:
            plot.draw(screen)

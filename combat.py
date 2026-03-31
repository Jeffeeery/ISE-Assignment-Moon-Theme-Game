# =============================================================================
#  Combat System
#  Attack logic | Catch mechanic | Boss AI helpers
# =============================================================================

import pygame
import random

ATTACK_COOLDOWN = 0.5   # seconds between player attacks
CATCH_HP_THRESHOLD = 0.25  # monster must be at ≤25% HP to catch

# ---------------------------------------------------------------------------
# Attack
# ---------------------------------------------------------------------------
class AttackManager:
    def __init__(self):
        self.cooldown = 0.0

    def update(self, dt: float):
        if self.cooldown > 0:
            self.cooldown -= dt

    def can_attack(self) -> bool:
        return self.cooldown <= 0

    def player_attack(self, player, enemy, effects_manager=None):
        """Player attacks an enemy. Returns True if the hit lands."""
        if not self.can_attack():
            return False
        damage = max(1, player.atk - enemy.defense)
        enemy.hp -= damage
        self.cooldown = ATTACK_COOLDOWN
        print(f"[Combat] Player hits {enemy.name} for {damage} dmg (HP: {enemy.hp}/{enemy.max_hp})")
        if effects_manager:
            effects_manager.spawn_slash(player.rect.centerx, player.rect.centery)
        return True

    def enemy_attack(self, enemy, player):
        """Enemy attacks the player."""
        damage = max(1, enemy.atk - player.defense)
        player.hp -= damage
        print(f"[Combat] {enemy.name} hits Player for {damage} dmg (HP: {player.hp}/{player.max_hp})")


# ---------------------------------------------------------------------------
# Catch Mechanic
# ---------------------------------------------------------------------------
class CatchSystem:
    def attempt_catch(self, monster, player_inventory: dict) -> bool:
        """Throw a Lunar Trap at a weakened monster."""
        if player_inventory.get("Lunar Trap", 0) <= 0:
            print("[Catch] No Lunar Traps available.")
            return False
        hp_ratio = monster.hp / monster.max_hp
        if hp_ratio > CATCH_HP_THRESHOLD:
            print(f"[Catch] {monster.name} is too strong! Weaken it first.")
            return False
        if monster.is_boss:
            print("[Catch] Cannot catch boss monsters.")
            return False
        # Catch rate increases as HP decreases
        catch_rate = 0.3 + (1 - hp_ratio) * 0.6
        success    = random.random() < catch_rate
        player_inventory["Lunar Trap"] -= 1
        if success:
            print(f"[Catch] Caught {monster.name}! 🎉")
        else:
            print(f"[Catch] {monster.name} broke free!")
        return success

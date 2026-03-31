# =============================================================================
#  Special Effects System
#  ParticleSystem | ScreenShake | AuraGlow | SlashTrail
# =============================================================================

import pygame
import random
import math

# ---------------------------------------------------------------------------
# Particle
# ---------------------------------------------------------------------------
class Particle:
    def __init__(self, x, y, color, vx, vy, lifetime, size=4):
        self.x        = float(x)
        self.y        = float(y)
        self.color    = color
        self.vx       = vx
        self.vy       = vy
        self.lifetime = lifetime
        self.age      = 0.0
        self.size     = size

    @property
    def alive(self) -> bool:
        return self.age < self.lifetime

    def update(self, dt: float):
        self.x   += self.vx * dt
        self.y   += self.vy * dt
        self.vy  += 60 * dt   # slight gravity
        self.age += dt

    def draw(self, screen: pygame.Surface):
        alpha  = max(0, int(255 * (1 - self.age / self.lifetime)))
        colour = (*self.color[:3], alpha)
        size   = max(1, int(self.size * (1 - self.age / self.lifetime)))
        surf   = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
        pygame.draw.circle(surf, colour, (size, size), size)
        screen.blit(surf, (int(self.x) - size, int(self.y) - size))


# ---------------------------------------------------------------------------
# Particle System
# ---------------------------------------------------------------------------
class ParticleSystem:
    def __init__(self):
        self.particles = []

    def update(self, dt: float):
        self.particles = [p for p in self.particles if p.alive]
        for p in self.particles:
            p.update(dt)

    def draw(self, screen: pygame.Surface):
        for p in self.particles:
            p.draw(screen)

    # ── Preset emitters ────────────────────────────────────────────────────
    def spawn_crop_burst(self, x: int, y: int):
        """Green spore burst when harvesting a crop."""
        for _ in range(20):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(40, 140)
            self.particles.append(Particle(
                x, y, (60, 220, 80),
                math.cos(angle) * speed,
                math.sin(angle) * speed - 80,
                lifetime=random.uniform(0.4, 0.9),
                size=random.randint(3, 6)
            ))

    def spawn_slash(self, x: int, y: int):
        """White arc particles on sword attack."""
        for _ in range(12):
            angle = random.uniform(-0.5, 0.5)
            speed = random.uniform(200, 400)
            self.particles.append(Particle(
                x, y, (240, 240, 255),
                math.cos(angle) * speed,
                math.sin(angle) * speed,
                lifetime=0.2,
                size=random.randint(2, 5)
            ))

    def spawn_catch_burst(self, x: int, y: int):
        """Blue shockwave ring on successful catch."""
        for i in range(30):
            angle = (2 * math.pi / 30) * i
            speed = random.uniform(100, 200)
            self.particles.append(Particle(
                x, y, (60, 160, 255),
                math.cos(angle) * speed,
                math.sin(angle) * speed,
                lifetime=0.5,
                size=4
            ))

    def spawn_heal(self, x: int, y: int):
        """Green aura pulse on healing."""
        for _ in range(16):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(20, 80)
            self.particles.append(Particle(
                x, y, (80, 255, 120),
                math.cos(angle) * speed,
                math.sin(angle) * speed - 40,
                lifetime=random.uniform(0.5, 1.0),
                size=5
            ))

    def spawn_death_dissolve(self, x: int, y: int, color: tuple):
        """Dust dissolve on monster death."""
        for _ in range(25):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(30, 120)
            self.particles.append(Particle(
                x, y, color,
                math.cos(angle) * speed,
                math.sin(angle) * speed,
                lifetime=random.uniform(0.5, 1.2),
                size=random.randint(3, 7)
            ))

    def spawn_boss_explosion(self, x: int, y: int):
        """Dark energy explosion on boss phase change."""
        for _ in range(60):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(100, 400)
            self.particles.append(Particle(
                x, y, (160, 20, 220),
                math.cos(angle) * speed,
                math.sin(angle) * speed,
                lifetime=random.uniform(0.6, 1.4),
                size=random.randint(4, 10)
            ))

    def spawn_forge_embers(self, x: int, y: int):
        """Orange ember sparks at crafting station."""
        for _ in range(10):
            self.particles.append(Particle(
                x + random.randint(-10, 10),
                y + random.randint(-5, 5),
                (255, random.randint(100, 180), 20),
                random.uniform(-40, 40),
                random.uniform(-120, -60),
                lifetime=random.uniform(0.4, 0.8),
                size=random.randint(2, 4)
            ))


# ---------------------------------------------------------------------------
# Screen Shake
# ---------------------------------------------------------------------------
class ScreenShake:
    def __init__(self):
        self.duration  = 0.0
        self.intensity = 0

    def trigger(self, duration: float = 0.4, intensity: int = 8):
        self.duration  = duration
        self.intensity = intensity

    def update(self, dt: float) -> tuple[int, int]:
        if self.duration > 0:
            self.duration -= dt
            ox = random.randint(-self.intensity, self.intensity)
            oy = random.randint(-self.intensity, self.intensity)
            return ox, oy
        return 0, 0

# 🌙 Selenova — Moon Theme RPG Game

> **CT029-3-2 Imaging and Special Effects | Group Assignment**
> Asia Pacific University of Technology & Innovation (APU) · 2026

---

## 📖 Overview

**Selenova** is a **pixel 2.5D RPG game** set on the Moon in the year 2157, where humanity has built a colony called *Selenova Base* after Earth's resources were depleted. Players take on the role of **Kael**, a newly arrived settler who must farm, craft, fight, catch, raise, and breed lunar monsters to protect the colony from the dangers lurking deep within the moon's craters.

The game is inspired by **Stardew Valley** (farming & life sim) and **Pokémon** (monster catching & breeding), fused into a single progression loop built with **Pygame**.

---

## 🎮 Game Concept

### Core Progression Loop

```
Farm Crops
    ↓
Craft Weapons & Tools
    ↓
Enter Dungeon → Fight Monsters → Catch Monsters
    ↓ (Level Up)
Raise Monsters at Ranch
    ↓ (Level Up Again)
Breed Monsters → Stronger Companions → Deeper Dungeon Floors
```

### 🗺️ World Structure

| Zone | Description |
|---|---|
| 🏘️ **Selenova Colony (Home Base)** | Safe hub — farm, craft, barter, raise & breed monsters |
| ⚔️ **The Crater Abyss (Dungeon)** | Multi-floor combat zone — fight, catch, and beat bosses |

---

## 🌱 Home Base Features

| Area | What You Do |
|---|---|
| **Farm Plots** | Plant, water & harvest lunar crops (Moon Wheat, Crystal Berries, Void Mushrooms) |
| **Crafting Station** | Combine crops + minerals to craft weapons, armor, and traps |
| **Monster Ranch** | Raised monsters live here, gain EXP passively over time |
| **Breeding Pen** | Unlocked at Lv.3 — combine two monsters to produce a new egg |
| **Barter Market** | Trade crops & monster drops with NPC Mira for rare seeds and gear |

---

## ⚔️ Dungeon — The Crater Abyss

| Floor | Biome | Enemies | Boss |
|---|---|---|---|
| **Floor 1** | Glowing Crystal Caves | Crater Sprites, Moon Slugs | Crystal Golem |
| **Floor 2** | Frozen Dark Zone | Frost Wolves, Ice Phantoms | Blizzard Titan |
| **Floor 3** | Core Lava Vents | Magma Crabs, Ember Drakes | Void Serpent |

---

## 📈 Progression Milestones

| Level | Unlock |
|---|---|
| Lv.0 | Farm only — plant and harvest crops |
| Lv.1 | **Crafting unlocked** — make weapons from crops & minerals |
| Lv.2 | **Dungeon Floor 1** accessible — fight and catch monsters with Lunar Traps |
| Lv.3 | **Monster Ranch** unlocked — raise caught monsters to boost their stats |
| Lv.4 | **Breeding Pen** unlocked — breed two monsters to hatch a new egg |
| Lv.5 | **Floor 2 & 3** accessible — deploy monster companions into battle |

---

## ✨ Special Effects

| Effect | Trigger | Type |
|---|---|---|
| Crop growth burst | Harvesting a tile | Particle — green spores upward |
| Crafting forge glow | Using crafting station | Ember particles + orange pulse |
| Sword slash arc | Player attack | White arc trail, fades 0.2s |
| Monster catch burst | Throwing Lunar Trap | Blue shockwave ring expanding |
| Healing aura | Consuming food item | Green pulse around player |
| Dungeon entry flash | Zone transition | White screen wipe |
| Boss phase change | Boss HP < 30% | Screen shake + dark energy explosion |
| Monster death | Enemy HP = 0 | Dissolve into dust particles |
| Egg hatch | Breeding complete | Shell crack + light pillar |

---

## 🎨 Art Style

- **Style:** Pixel Art 2.5D (top-down isometric perspective)
- **Tile Size:** 32×32 pixels
- **Sprites:** 4-directional walk cycles (up / down / left / right)
- **Depth:** Y-sort painter's algorithm — objects higher on screen appear further away
- **Parallax Layers in Dungeon:**
  - Layer 1 (far): starfield / cave wall
  - Layer 2 (mid): stalactites / rock formations
  - Layer 3 (near): ground tiles + entities

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| **Python 3.11+** | Core language |
| **Pygame 2.x** | 2D game engine |
| **Aseprite** | Pixel sprite & animation creation |
| **GIMP / Photoshop** | Background & texture art |
| **Audacity** | SFX & audio editing |
| **Tiled** | Tilemap level design |

---

## 📁 Project Structure

```
selenova/
├── main.py                  # Game loop & state manager (MENU / HOME / DUNGEON)
├── player.py                # Kael — stats, movement, level, inventory
├── homebase.py              # Farm grid, crafting station, ranch, breeding pen
├── dungeon.py               # Floor loader, room generator, wave spawner
├── combat.py                # Attack logic, catch mechanic, boss AI
├── monsters.py              # Monster data, stats, abilities, breeding rules
├── effects.py               # ParticleSystem, ScreenShake, AuraGlow classes
├── ui.py                    # HUD, barter menu, inventory panel, HP bars
├── data/
│   └── monsters.json        # Monster stats, drop table, breed combinations
└── assets/
    ├── sprites/             # Player, monster, NPC, crop, tile sprites
    ├── backgrounds/         # Home base, dungeon floor, parallax layer art
    └── audio/               # bgm_home.ogg, bgm_dungeon.ogg, sfx_*.wav
```

---

## 🚀 Getting Started

### Prerequisites

```bash
python --version   # Python 3.11+
pip install pygame
```

### Installation

```bash
# Clone the repository
git clone https://github.com/Jeffeeery/ISE-Assignment-Moon-Theme-Game.git
cd ISE-Assignment-Moon-Theme-Game

# Install dependencies
pip install -r requirements.txt

# Run the game
python main.py
```

---

## 📋 Assignment Details

| Item | Detail |
|---|---|
| **Module** | CT029-3-2 Imaging and Special Effects |
| **Type** | Group Project (4 members) |
| **Weightage** | 60% of overall module |
| **Engine** | Pygame (2D) |
| **Levels** | 2 (Home Base + Dungeon) |

### 👥 Group Members & Task Division

| Member | Responsibility |
|---|---|
| Member 1 | Home Base — farm system, crafting, barter UI, crop sprites |
| Member 2 | Dungeon — combat engine, enemy AI, catch mechanic, boss fight |
| Member 3 | Special Effects — particle system, screen shake, aura glows, transitions |
| Member 4 | Audio, background art, narrative storyboard, report |

---

## 📜 Storyline

> *Year 2157. Earth's soil is barren. Humanity's last hope lies on the Moon — vast, mineral-rich, and untamed. A colony called **Selenova Base** was built inside pressurized biodomes on the lunar surface. Colonists grow genetically-modified crops under artificial light and trade goods using a barter system. But the deep craters are home to **Lunar Beasts** — mutated creatures born from cosmic radiation. You are **Kael**, a newly arrived settler. Farm to survive. Craft to fight. Catch to grow stronger. Protect Selenova.*

---

## 📦 Submission Checklist

- [ ] Complete game files (code, assets, audio) zipped
- [ ] 5–7 minute video demo (gameplay, narrative, special effects)
- [ ] PDF report (intro, storyboard, screenshots, SFX explanation, conclusion, workload matrix, references)

---

## 📄 License

This project is created for academic purposes at APU. All assets and code are original work unless otherwise cited.

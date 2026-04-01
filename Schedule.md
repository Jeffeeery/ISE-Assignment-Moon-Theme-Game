# Selenova — Development Schedule
### April 1 – May 17, 2026 (6.5 Weeks)

---

## Week 1 — Apr 1–7 | Setup & Design Foundation

**Goal:** Everyone aligned, environment ready, art direction locked.

| Task | Who |
|---|---|
| Finalize character & monster concept sketches | M4 |
| Set up Python + Pygame on all machines, clone repo | All |
| Design tileset style (32x32 pixel, isometric angle) | M1 + M4 |
| Decide color palette for Home Base vs Dungeon | M4 |
| Plan farm grid layout & UI wireframes | M1 |
| Plan dungeon room layout & combat flow | M2 |

**Milestone:** Everyone can run `main.py` and all agree on the visual style.

---

## Week 2 — Apr 8–14 | Core Systems Built

**Goal:** The two main gameplay systems work in isolation.

| Task | Who |
|---|---|
| Farm grid — plant, water, harvest working | M1 |
| Player movement — 4-directional with sprite placeholder | M2 |
| Basic enemy spawn + chase AI in dungeon | M2 |
| Particle system class + crop burst effect | M3 |
| Home Base tilemap + background art (draft) | M4 |
| State manager — switch between HOME and DUNGEON | M1 |

**Milestone:** Can farm crops at Home Base AND walk around in Dungeon.

---

## Week 3 — Apr 15–21 | Level 1 Complete

**Goal:** Home Base is fully playable end-to-end.

| Task | Who |
|---|---|
| Crafting station UI + recipe system | M1 |
| Barter market NPC (Mira) interaction | M1 |
| HUD — HP bar, EXP bar, level display, inventory | M3 |
| Forge ember particles + healing aura effect | M3 |
| Player walk/idle sprite animations (4-dir) | M4 |
| Home Base BGM + harvest/craft sound effects | M4 |

**Milestone:** Full Home Base loop — farm → craft → barter → level up.

---

## Week 4 — Apr 22–28 | Dungeon & Combat Complete

**Goal:** Dungeon Floor 1 + Floor 2 fully playable with catch mechanic.

| Task | Who |
|---|---|
| Combat system — attack, damage, cooldown | M2 |
| Catch mechanic — Lunar Trap throw + success/fail | M2 |
| Floor 1 boss: Crystal Golem AI + stomp attack | M2 |
| Floor 2 enemies: Frost Wolf, Ice Phantom | M2 |
| Sword slash arc + catch burst + death dissolve particles | M3 |
| Screen shake on boss hit | M3 |
| Dungeon parallax background (3 layers) + dungeon SFX | M4 |
| Monster Ranch UI — view caught monsters | M1 |

**Milestone:** Full dungeon run — fight waves → catch a monster → defeat Floor 1 boss.

---

## Week 5 — Apr 29 – May 5 | Integration & Polish

**Goal:** All systems connected, breeding works, boss 2 done.

| Task | Who |
|---|---|
| Breeding Pen system — combine two monsters → egg → hatch | M1 |
| Floor 2 boss: Blizzard Titan (+ phase change) | M2 |
| Boss phase change explosion effect | M3 |
| Zone transitions — screen wipe entering dungeon/home | M3 |
| Egg hatch light pillar + shell crack particles | M3 |
| Monster companion deploy system (Lv.5 unlock) | M2 |
| All sprites finalized — monsters, crops, NPC | M4 |
| Full audio pass — all SFX wired up | M4 |
| **Full integration testing as a group** | All |

**Milestone:** Complete playthrough from start → Farm → Craft → Dungeon → Boss 2 → Breed.

---

## Week 6 — May 6–12 | Bug Fixes, Report & Video

**Goal:** Submission-ready product.

| Task | Who |
|---|---|
| Bug fix sprint (collect issues from Week 5 testing) | M1 + M2 |
| Main menu screen + game over / win screen | M3 |
| Write PDF report — intro, storyboard, screenshots, SFX explanation | M4 + All |
| Workload matrix in report | All |
| Record 5–7 min gameplay video demo | All |
| Final playthrough — check all effects, all levels work | All |

**Milestone:** Report drafted, video recorded, game is stable.

---

## Final Week — May 13–17 | Submission

| Day | Task |
|---|---|
| **May 13 (Wed)** | Final round of bug fixes from video review |
| **May 14 (Thu)** | Proofread & finalize PDF report |
| **May 15 (Fri)** | Zip all files (code + assets + audio + report + video) |
| **May 16 (Sat)** | Buffer day — last-minute fixes only |
| **May 17 (Sun) 11PM** | **Submit on Moodle** |

---

## Summary View

```
Apr  1–7     ██░░░░░  Week 1 — Setup & Design
Apr  8–14    ████░░░  Week 2 — Core Systems
Apr 15–21    ██████░  Week 3 — Level 1 Complete
Apr 22–28    ████████ Week 4 — Dungeon & Combat
Apr 29–May 5 ██████░  Week 5 — Integration & Polish
May  6–12    ████░░░  Week 6 — Bug Fix, Report, Video
May 13–17    ███░░░░  Final  — Submission
```

---

## Key Rules

- **Commit to GitHub daily** — each member pushes their progress every day
- **Weekly sync** — 30 min group call every Sunday to check blockers
- **No new features after May 6** — polish and fix only
- **Report writing starts May 6** — don't leave it to the last 2 days

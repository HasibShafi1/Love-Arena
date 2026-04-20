# ❤️ LOVE ARENA — PyOpenGL Arcade Shooter

![Game Style](https://img.shields.io/badge/Style-Indie--Meme-FF69B4)
![Graphics](https://img.shields.io/badge/Graphics-PyOpenGL-cyan)
![Platform](https://img.shields.io/badge/Platform-Windows-blue)

**LET LOVE NEVER FIND YOU.**

**LOVE ARENA** is a polished, mathematically-driven 2D survival shooter where you play as a geometric "Boy" trapped inside a dark, neon-lit arena. Your mission? Reject the endless waves of flying hearts using your **Ice Shards of Rejection**.

---

## 🎮 Gameplay Features

- **Mathematical Hearts**: Enemies aren't just sprites; they are rendered using real-time parametric equations (`x = 16sin³(t)`).
- **Dynamic Difficulty (Rage Levels)**: The more hearts you reject, the angrier they get. Spawn rates and movement speeds scale up as your score climbs.
- **Procedural Sound Design**: Every sound effect (Shoot, Hit, Explosion) is synthesized from pure sine waves and noise via code — no external audio files required (though custom meme assets like `nope` and `na nan na` are fully supported!).
- **Indie-Meme Aesthetic**: Dark violet backgrounds, cyan highlights, and dramatic "Death Freezes" combine for a premium arcade feel.
- **High Score System**: Your best rejection counts are saved locally to track your progress.

---

## 🎹 Controls

| Action | Control |
|---|---|
| **Move** | `W` `A` `S` `D` |
| **Aim** | `Mouse Cursor` |
| **Reject (Shoot)** | `Left Click` |
| **Pause** | `ESC` |
| **Retry (Game Over)** | `R` |

---

## 🛠️ Technical Details (For Students/Engineers)

- **Engine Layer**: Direct calls to **PyOpenGL** for all vertex rendering, coordinate transformations, and alpha blending.
- **Trigonometry**: Uses `atan2` for precise mouse tracking and vector normalization for smooth 8-way movement.
- **Texture Mapping**: Implements a custom text-caching system that renders Pygame fonts into OpenGL textures on-the-fly.
- **VFX System**: Includes screen-shake algorithms, particle-shatter physics, and ambient parallax background symbols.

---

## 🚀 How to Run

### 1. Prerequisites
- Python 3.8+
- OpenGL compatible graphics card

### 2. Quick Start
Simply run the included launcher script:
```powershell
python run.py
```
*Note: This script automatically detects the virtual environment and launches the main application.*

### 3. Manual Setup (Optional)
If you prefer to install dependencies yourself:
```bash
pip install pygame PyOpenGL
python ArenaShooter/main.py
```

---

## 📁 Project Structure
```text
.
├── ArenaShooter/
│   ├── main.py            # App Entry & State Machine
│   ├── game.py            # Game Logic & Collision
│   ├── renderer.py        # pure OpenGL Drawing
│   ├── player.py          # Player Class & Inputs
│   ├── enemy.py           # Heart Varieties & AI
│   ├── audio_manager.py   # Synthesis & Audio Loading
│   ├── text_renderer.py   # Texture-mapped Typography
│   └── assets/            # Audio & Highscore data
├── run.py                 # Intelligent Launcher
└── DOCUMENTATION.txt      # Exhaustive Technical Breakdown
```

---

## 🏆 Presentation Guide
If you are presenting this for a Computer Graphics project, refer to **`DOCUMENTATION.txt`** for a script on how to explain the math, the OpenGL pipeline, and the procedural audio logic to your instructors.

---

**© 2024 LOVE ARENA | Created for Computer Graphics Presentation**

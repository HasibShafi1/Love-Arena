==============================================================
                     LOVE ARENA
          A PyOpenGL + Pygame Academic Project
==============================================================

LET LOVE NEVER FIND YOU.

--------------------------------------------------------------
HOW TO RUN
----------
From the project root (e:\Computer Graphics Project\):

    python run.py

The launcher automatically activates the virtual environment.
No manual activation step required.

--------------------------------------------------------------
CONTROLS
--------
  WASD          Move the boy
  Mouse         Aim your ice shard launcher
  Left Click    Fire ice shard of rejection
  ESC           Pause / Return to menu

--------------------------------------------------------------
GAME OBJECTIVE
--------------
Survive inside the Love Arena.
Flying hearts will endlessly chase you.

Reject as many hearts as possible.
Your rejection count is your score.

When a heart touches you, you lose health.
When health reaches zero:

  LOVE FOUND YOU.

--------------------------------------------------------------
ENEMY TYPES
-----------
  Red Heart       — Standard speed. The classic threat.
  Pink Heart      — Smaller and faster. Harder to hit.
  Dark Broken Heart — Slow but enormous. Takes 4 hits to destroy.

--------------------------------------------------------------
SCORING
-------
  Rejected:           Current session heart rejection count
  Best Rejection:     All-time high score (saved to highscore.txt)

--------------------------------------------------------------
PROJECT FILES
-------------
  main.py           App entry point and State Machine
  game.py           Game logic, collision, spawning
  renderer.py       All OpenGL drawing (hearts, boy, ice shards)
  player.py         Player movement and shooting logic
  enemy.py          Heart enemy types and AI
  bullet.py         Ice Shard projectile behavior
  particles.py      Particle effects and ambient world
  audio_manager.py  Sound synthesis and playback
  text_renderer.py  OpenGL texture-mapped text rendering
  utils.py          Math helpers (distance, angle)
  run.py            Launcher with venv auto-detection
  assets/audio/     Audio storage (drop faaah.wav here for real sound)

--------------------------------------------------------------
OPTIONAL: REAL FAAAH SOUND
---------------------------
To use the real viral "faaah" meme sound on game over:

  1. Find or download faaah.wav
  2. Place it at:
     e:\Computer Graphics Project\venv\ArenaShooter\assets\audio\faaah.wav
  3. Restart the game

The game auto-generates a fallback bass-drop sound if the file
is missing, so it will NEVER crash during a live presentation.

--------------------------------------------------------------
DEPENDENCIES
------------
  Python 3.x
  PyOpenGL
  Pygame

All installed inside the venv. Run via run.py only.

==============================================================

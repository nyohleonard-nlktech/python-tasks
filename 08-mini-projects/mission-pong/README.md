# Mission Pong

A graphical Pong-inspired game built with Python's Tkinter GUI toolkit. The game includes an entry screen, player paddle controls, a computer opponent, moving obstacles, particles, score, lives, and multiple sectors.

## Run

```bash
python 08-mini-projects/mission_pong.py
```

Tkinter and a desktop graphical environment are required. Tkinter is commonly bundled with desktop Python distributions, but may need to be installed separately on some Linux systems.

## Controls

- **W / S** or **Up / Down:** move the paddle.
- **Mouse:** aim the paddle.
- **Escape:** pause or resume.
- **Enter:** confirm or continue where prompted.

## Architecture to explore

- `Particle` models short-lived visual effects.
- `Obstacle` stores obstacle geometry and movement.
- `MissionPong` owns the main game state, canvas, input bindings, rendering, and update loop.
- Tkinter's `after()` schedules the next animation frame.

## Suggested reading order

1. Read the constants and level configuration.
2. Study the `Particle` and `Obstacle` classes.
3. Find the `MissionPong` constructor and note the state variables.
4. Follow the keyboard and mouse event handlers.
5. Trace the frame loop and collision logic.
6. Identify how screen states change between entry, playing, paused, and game over.

## Practice

Change a level's obstacle count, add a new sector, or adjust the paddle size. Make one change at a time and test it. This is a larger project; do not try to understand every method in one sitting.

# AGENTS.md

## Project overview

Small Python 3.14 command-line implementation of kivi-paperi-sakset (rock-paper-scissors).

- [src/index.py](src/index.py) provides the interactive entry point.
- [src/kps.py](src/kps.py) contains the game loop, game-mode factory, and game-mode subclasses.
- [src/tuomari.py](src/tuomari.py) records wins, losses, and draws.
- [src/tekoaly.py](src/tekoaly.py) implements the basic cycling AI.
- [src/tekoaly_parannettu.py](src/tekoaly_parannettu.py) implements the memory-based AI.

Run the application from the project root:

```sh
uv sync
uv run src/index.py

## Conventions

- Application is based on uv
- Agents must use existing code as much as possible. Game logic must not be rewritten.
- Entire project lives inside folder kivi-paperi-sakset. Agents must not go outside of the folder.
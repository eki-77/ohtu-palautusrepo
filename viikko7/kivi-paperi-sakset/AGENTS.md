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
uv run src/web.py
```

The web application is available at `http://127.0.0.1:5000/`.

Tests use the Python unittest runner:

```sh
uv run python -m unittest discover -s tests -v
uv run python -m unittest tests.test_web.WebPeliTest.test_tavallista_tekoalya_vastaan_paivittaa_pisteen
```

## Conventions

- Application is based on uv
- Agents must use existing code as much as possible. Game logic must not be rewritten.
- Reuse `Tuomari` for scoring and `Tekoaly` / `TekoalyParannettu` for opponent behavior.
- Valid web moves are `k`, `p`, and `s`.
- Keep the CLI flow in `src/index.py` and `src/kps.py`; put Flask routes and browser state in `src/web.py`.
- Web templates belong in `src/templates/` and static assets in `src/static/`.
- Entire project lives inside folder kivi-paperi-sakset. Agents must not go outside of the folder.
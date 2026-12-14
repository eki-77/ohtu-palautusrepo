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

The HTTP-level web tests use Robot Framework and require the web app to be running. Start the server in one terminal:

```sh
uv sync
uv run src/web.py
```

In another terminal, from the project root, run or inspect the Robot suite:

```sh
uv run robotcode analyze code tests/web_game.robot
uv run robotcode discover tests tests/
uv run robotcode robot tests/
uv run robotcode robot -bl "Tests.Web Game.Game Modes Are Available" tests/
```

To run all four steps in one line (stopping if any step fails):

```sh
uv run robotcode analyze code tests/web_game.robot && uv run robotcode discover tests tests/ && uv run robotcode robot tests/ && uv run robotcode robot -bl "Tests.Web Game.Game Modes Are Available" tests/
```

The last step reruns `Game Modes Are Available` separately after the full suite.

## Conventions

- Application is based on uv
- Agents must use existing code as much as possible. Game logic must not be rewritten.
- Reuse `Tuomari` for scoring and `Tekoaly` / `TekoalyParannettu` for opponent behavior.
- Valid web moves are `k`, `p`, and `s`.
- A game ends as soon as either player reaches three wins with at least two-win difference; draws do not count toward the target.
- Keep the CLI flow in `src/index.py` and `src/kps.py`; put Flask routes and browser state in `src/web.py`.
- Web templates belong in `src/templates/` and static assets in `src/static/`.
- Robot Framework web tests live in `tests/web_game.robot` and exercise the running Flask app over HTTP.
- Entire project lives inside folder kivi-paperi-sakset. Agents must not go outside of the folder.
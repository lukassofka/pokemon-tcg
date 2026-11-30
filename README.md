# Pokémon Trading Card Game Autoplay

A self-learning project: agents that play the Pokémon Trading Card Game,
built to learn software design, data science, search algorithms and machine learning along the way.

It started from the Kaggle "PTCG AI Battle Challenge" but does not compete in it: Kaggle's
game engine is used as a tool to play games on. Later the project will get its own engine.

Project was deeply inspired by AlphaGo and other game-playing AIs.


## Goals

1. Agents that choose their moves with data science and search algorithms
2. Agents that learn the game with machine learning
3. Combining these methods to find the best play
4. Making it fast: parallel games, profiling, other languages called from Python
5. An own game engine and a dataset of all cards to train the agents on
6. A proof of concept that reads the real game client's screen and plays it

## Requirements

- [uv](https://docs.astral.sh/uv/), which installs Python 3.12 and all dependencies
- `make`
- Developed on Linux.
- Optional: [draw.io desktop](https://www.drawio.com/) to export the diagrams (`make diagrams`)

## Getting started

```bash
git clone https://github.com/lukassofka/pokemon-tcg pokemon_tcg
cd pokemon_tcg
make setup
make play
```

## License

MIT, see [LICENSE](LICENSE).

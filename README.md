# Pokémon Trading Card Game Autoplay

A self-learning project: the goal is to create agents capable of playing and ideally winning the Pokémon TCG.

The project started from the Kaggle "PTCG AI Battle Challenge" but does not compete in it. Kaggle's
game engine is used as a tool to play games on in the early stages of the project. Later the project will hopefully get its own engine and more sophisticated agents.

The project was deeply inspired by AlphaGo and other game-playing AIs.


## Goals

1. Agents that choose their moves with data science and search algorithms
2. Agents that learn the game with machine learning
3. Combining these methods to find the best play
4. Making it fast: parallel games, profiling, other languages called from Python
5. Its own game engine and a dataset of all cards to train the agents on
6. A proof of concept that reads the real game client's screen and plays it

## Status
Very early stage: exploring the Kaggle engine. I'm trying to understand the data and build tools to see the changes across decisions in a single game. That includes building Python notebooks to visualize the relations and explore the logs.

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

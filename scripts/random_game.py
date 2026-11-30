# File: random_game.py
# Brief: First model to try out the possibilities of the project
#
# Author: Lukas Sofka
# Email: lukassofka@gmail.com

import random

import log
from kaggle_environments.envs.cabt.cabt import deck
from kaggle_environments.envs.cabt.cg.game import (
    battle_finish,
    battle_select,
    battle_start,
)

# Setup the env
log.start_log()
observation, start_data = battle_start(deck, deck)


# Log every observation
@log.log_decision
def choose_random_moves(observation):
    select = observation["select"]

    # n = number of options, k = number of chosen options
    n = len(select["option"])
    k = random.randint(select["minCount"], min(select["maxCount"], n))

    return random.sample(range(n), k)


# Game cycle
while observation["current"]["result"] == -1:
    # Make move
    indices = choose_random_moves(observation=observation)
    observation = battle_select(indices)

    # rprint(observation)
    # time.sleep(5)


# Clean up after the game
log.end_log(observation)
battle_finish()

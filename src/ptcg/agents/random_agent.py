# File: random_agent.py
# Brief: Random agent: picks a random number of allowed options
#
# Author: Lukas Sofka
# Email: lukassofka@gmail.com

import random


def random_agent(observation: dict) -> list[int]:
    """Picks a random number of options."""
    select = observation["select"]

    # n = number of options, k = number of chosen options
    n = len(select["option"])
    k = random.randint(select["minCount"], min(select["maxCount"], n))

    return random.sample(range(n), k)

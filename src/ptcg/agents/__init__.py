# Brief: Agents: the shared Agent type (observation → chosen option indices)

from collections.abc import Callable

Agent = Callable[[dict], list[int]]

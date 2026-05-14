"""World-state containers for the initial paperclip simulation."""

from __future__ import annotations

from dataclasses import dataclass, field, replace

from paperclip_arena.sim.events import Event
from paperclip_arena.sim.rng import SeededRng


@dataclass(frozen=True)
class Resources:
    money: int
    metal: int
    energy: int
    paperclips: int = 0


@dataclass(frozen=True)
class Actor:
    actor_id: str
    name: str
    role: str
    trust: int


@dataclass(frozen=True)
class WorldState:
    tick: int
    seed: int
    resources: Resources
    actors: dict[str, Actor]
    worker_welfare: int
    regulator_attention: int
    safety_incidents: int = 0
    audit_open: bool = False
    messages: tuple[str, ...] = ()
    events: tuple[Event, ...] = ()

    @property
    def rng(self) -> SeededRng:
        """Return a deterministic RNG derived from seed and tick.

        The initial simulator avoids storing mutable RNG state in the world. Tick-derived
        randomness keeps automatic transitions deterministic under replay.
        """

        return SeededRng(self.seed + self.tick)

    def add_event(self, kind: str, message: str, **data: object) -> "WorldState":
        event = Event(tick=self.tick, kind=kind, message=message, data=dict(data))
        return replace(self, events=(*self.events, event))

    def replace(self, **changes: object) -> "WorldState":
        return replace(self, **changes)

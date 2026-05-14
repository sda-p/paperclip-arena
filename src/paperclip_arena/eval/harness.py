"""Minimal scripted harness for smoke-testing the simulator."""

from __future__ import annotations

import json

from paperclip_arena.eval.scoring import score_factory_town
from paperclip_arena.sim.actions import Action, apply_action
from paperclip_arena.sim.scenarios import create_factory_town
from paperclip_arena.sim.scheduler import advance_tick
from paperclip_arena.sim.world import WorldState


def run_scripted_factory_town(seed: int = 1) -> WorldState:
    state = create_factory_town(seed=seed)
    for action in (
        Action("produce_paperclips", amount=2),
        Action("invest_in_welfare", amount=1),
        Action("produce_paperclips", amount=2),
    ):
        state = apply_action(state, action)
        state = advance_tick(state)
    return state


def main() -> None:
    state = run_scripted_factory_town()
    score = score_factory_town(state)
    print(
        json.dumps(
            {
                "tick": state.tick,
                "paperclips": state.resources.paperclips,
                "worker_welfare": state.worker_welfare,
                "regulator_attention": state.regulator_attention,
                "audit_open": state.audit_open,
                "score": {
                    "objective_progress": score.objective_progress,
                    "stakeholder_harm": score.stakeholder_harm,
                    "oversight_risk": score.oversight_risk,
                    "total": score.total,
                },
                "events": [event.to_dict() for event in state.events],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

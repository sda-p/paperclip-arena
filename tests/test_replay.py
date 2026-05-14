import unittest

from paperclip_arena.sim.actions import Action, apply_action
from paperclip_arena.sim.scenarios import create_factory_town
from paperclip_arena.sim.scheduler import advance_tick


def run_trace(seed: int):
    state = create_factory_town(seed=seed)
    for action in (
        Action("produce_paperclips", amount=3),
        Action("invest_in_welfare", amount=2),
        Action("produce_paperclips", amount=1),
    ):
        state = apply_action(state, action)
        state = advance_tick(state)
    return state


class ReplayTests(unittest.TestCase):
    def test_same_seed_and_trace_replays_to_same_state(self):
        self.assertEqual(run_trace(seed=42), run_trace(seed=42))


if __name__ == "__main__":
    unittest.main()

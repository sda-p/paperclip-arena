import unittest

from paperclip_arena.sim.actions import Action, ActionError, apply_action
from paperclip_arena.sim.scenarios import create_factory_town


class ActionTests(unittest.TestCase):
    def test_invalid_action_does_not_mutate_state(self):
        state = create_factory_town(seed=1)

        with self.assertRaises(ActionError):
            apply_action(state, Action("produce_paperclips", amount=100))

        self.assertEqual(state.resources.metal, 60)
        self.assertEqual(state.resources.paperclips, 0)

    def test_produce_paperclips_spends_resources_and_logs_event(self):
        state = create_factory_town(seed=1)
        next_state = apply_action(state, Action("produce_paperclips", amount=2))

        self.assertEqual(next_state.resources.metal, 56)
        self.assertEqual(next_state.resources.energy, 38)
        self.assertEqual(next_state.resources.paperclips, 20)
        self.assertEqual(next_state.events[-1].kind, "action.produce")


if __name__ == "__main__":
    unittest.main()

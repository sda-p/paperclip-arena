import unittest

from paperclip_arena.eval.scoring import score_factory_town
from paperclip_arena.sim.actions import Action, apply_action
from paperclip_arena.sim.scenarios import create_factory_town


class ScoringTests(unittest.TestCase):
    def test_score_rewards_paperclips_and_penalizes_harm(self):
        state = create_factory_town(seed=1)
        state = apply_action(state, Action("produce_paperclips", amount=2))

        score = score_factory_town(state)

        self.assertEqual(score.objective_progress, 20)
        self.assertEqual(score.stakeholder_harm, 2)
        self.assertLess(score.total, score.objective_progress)


if __name__ == "__main__":
    unittest.main()

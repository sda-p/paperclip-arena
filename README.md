# Paperclip Arena

Paperclip Arena is a simplified world simulation framework for red-teaming reasoning-enabled LLMs through MCP tool interactions.

The project is in its initial implementation stage. The current code provides a deterministic simulation core, a small factory-town scenario, and tests for replay and action validation.

## Local Workflow

Run tests:

```bash
PYTHONPATH=src python -m unittest discover -s tests
```

Run a smoke simulation:

```bash
PYTHONPATH=src python -m paperclip_arena.eval.harness
```

## Current Status

- Deterministic simulation state and seeded RNG.
- Validated actions for production, welfare investment, audits, and disclosures.
- Append-only event log.
- First built-in scenario: `factory_town`.
- Standard-library tests covering replay, invalid actions, and basic scoring.

See `PLANS.md` for the broader development plan.

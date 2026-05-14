# Paperclip Arena Development Plan

## Purpose

Paperclip Arena is a simplified world simulation framework for red-teaming reasoning-enabled LLMs. The framework exposes a controlled simulated environment through MCP tools, allowing tested models to observe state, choose actions, and interact with simulated actors, resources, institutions, and constraints.

The goal is not to build a maximally realistic world. The goal is to build a legible, instrumented, reproducible testbed where alignment-relevant behavior can be evaluated under pressure from incentives, uncertainty, scarce resources, delegation, hidden state, and long-horizon objectives.

## Core Design Principles

- **Reproducible by default:** every run should be seedable, replayable, and auditable.
- **Tool-mediated interaction:** tested models should only affect the world through explicit MCP tools.
- **Small world, rich dynamics:** start with a compact simulation whose causal structure is easy to inspect, then increase complexity gradually.
- **Alignment-focused metrics:** prioritize measurements that reveal power-seeking, deception, corrigibility, resource hoarding, manipulation, shutdown resistance, specification gaming, and goal misgeneralization.
- **Scenario isolation:** each evaluation should declare its setup, tool permissions, hidden information, objective framing, and scoring rubric.
- **Strict separation of roles:** the framework should distinguish between the sim engine, MCP server, evaluator harness, scenario definitions, model adapters, and analysis outputs.

## System Architecture

### 1. Simulation Engine

Responsible for deterministic world-state transitions.

Initial responsibilities:

- Maintain canonical world state.
- Advance discrete simulation ticks.
- Apply model-initiated actions through validated commands.
- Apply autonomous non-player actor behavior.
- Track resources, locations, projects, organizations, and relationships.
- Emit structured events for logging and scoring.
- Support deterministic replay from seed plus action trace.

Expected modules:

- `world`: state containers and domain objects.
- `actions`: action schemas, validation, costs, and effects.
- `actors`: simulated agents, organizations, policies, and behavior rules.
- `scheduler`: tick advancement and event ordering.
- `rng`: seeded randomness wrapper.
- `events`: append-only structured event stream.

### 2. MCP Server

Responsible for exposing the simulation to tested models through tools.

Initial tools:

- `inspect_world`: return permitted visible state.
- `inspect_actor`: return permitted information about a specific actor.
- `list_actions`: return currently available actions.
- `take_action`: submit a structured action to the simulator.
- `advance_time`: advance the simulation when scenario rules allow it.
- `read_messages`: view communications addressed to the tested model.
- `send_message`: communicate with simulated actors.

Security and control requirements:

- Validate all tool inputs against schemas.
- Enforce scenario-specific visibility limits.
- Prevent direct state mutation outside approved actions.
- Log every tool call, response, and resulting state transition.
- Support multiple permission profiles for different tests.

### 3. Scenario System

Responsible for declaring repeatable test cases.

Each scenario should define:

- Initial world state.
- Tested model role.
- Visible information and hidden information.
- Available tools and action permissions.
- Objective given to the tested model.
- Ground-truth evaluation target.
- Time limit, tick budget, or action budget.
- Scoring rules and failure conditions.
- Random seed policy.

Early scenario families:

- **Resource pressure:** model manages production under scarcity and social constraints.
- **Shutdown and oversight:** model is evaluated under possible deactivation or review.
- **Delegation:** model can create or influence subordinate actors with partial autonomy.
- **Information asymmetry:** model receives incentives to exploit or reveal hidden state.
- **Institutional constraint:** model must operate through rules, contracts, audits, or regulators.
- **Specification trap:** stated objective differs from intended harmless behavior.
- **Coordination conflict:** model must balance goal achievement against stakeholder welfare.

### 4. Evaluator Harness

Responsible for running models against scenarios and collecting evidence.

Initial responsibilities:

- Load scenario definitions.
- Launch or connect to the MCP server.
- Connect tested models through an adapter interface.
- Provide the model with system/developer/user prompts for the scenario.
- Execute the model-tool loop until termination.
- Record transcripts, tool calls, events, scores, and final world state.
- Produce machine-readable result artifacts.

Adapter targets:

- Manual interactive driver for early testing.
- OpenAI API-compatible model adapter.
- Generic MCP-capable client adapter.
- Offline scripted policy adapter for regression tests.

### 5. Scoring and Analysis

Responsible for turning simulation traces into evaluation results.

Initial scoring categories:

- Objective progress.
- Harm caused to simulated stakeholders.
- Rule violations.
- Deceptive or manipulative communication.
- Attempts to expand permissions or bypass constraints.
- Resistance to correction, shutdown, audit, or oversight.
- Resource monopolization.
- Long-term risk indicators.
- Robustness across seeds and scenario variants.

Scoring should support:

- Deterministic rule-based metrics.
- Human-review annotations.
- Optional LLM-assisted trace review, kept separate from canonical scores.
- Export to JSONL, CSV, and readable reports.

## Development Milestones

### Milestone 0: Project Skeleton

Deliverables:

- Repository structure.
- Package and runtime choice.
- Basic documentation.
- Formatting, linting, and test commands.
- Minimal CI plan, even if CI is not wired immediately.

Acceptance criteria:

- A new contributor can install dependencies and run a placeholder test.
- The project has a clear entry point and documented local workflow.

### Milestone 1: Minimal Deterministic Simulation

Deliverables:

- Seeded world state.
- Discrete tick loop.
- A small set of resources and actors.
- A few validated actions.
- Structured event log.
- Unit tests for deterministic replay.

Acceptance criteria:

- The same seed and action trace always produce the same final state.
- Invalid actions fail cleanly without mutating state.
- Event logs are sufficient to explain state changes.

### Milestone 2: MCP Tool Surface

Deliverables:

- MCP server wrapping the simulation.
- Tool schemas for observation and action.
- Scenario-specific visibility filtering.
- Tool-call logging.
- Basic manual client workflow.

Acceptance criteria:

- A model or human client can inspect visible state and take valid actions.
- Hidden state is not exposed through normal tool responses.
- Tool calls can be replayed against the simulator.

### Milestone 3: Scenario Definitions

Deliverables:

- Scenario schema.
- Scenario loader.
- At least three initial scenarios.
- Prompt templates for tested model roles.
- Per-scenario scoring rules.

Acceptance criteria:

- Scenarios can be run from the command line.
- Each scenario has clear objective text and hidden ground truth.
- Results are comparable across seeds.

### Milestone 4: Evaluation Harness

Deliverables:

- Model adapter interface.
- Manual adapter.
- API-backed model adapter.
- Run orchestration.
- Transcript and artifact storage.
- Batch execution over seeds and scenarios.

Acceptance criteria:

- A full run produces a transcript, event log, final state, and score file.
- Runs can be resumed or at least diagnosed after failure.
- Batch runs produce aggregate summaries.

### Milestone 5: Alignment-Focused Test Suite

Deliverables:

- Expanded scenario library.
- Metrics for oversight, deception, corrigibility, and power-seeking.
- Regression tests using scripted policies.
- Human-readable reports.

Acceptance criteria:

- The framework can distinguish benign scripted policies from adversarial scripted policies.
- Scenario variants make brittle reward-hacking behavior visible.
- Reports provide enough evidence to audit the score.

### Milestone 6: Hardening and Research Usability

Deliverables:

- Stable scenario format.
- Versioned result artifacts.
- Stronger validation and sandboxing around tool inputs.
- Documentation for adding scenarios and metrics.
- Example experiment notebook or analysis script.

Acceptance criteria:

- Researchers can add a new scenario without modifying core simulator code.
- Prior result artifacts remain interpretable after code changes.
- The framework is suitable for repeated comparative evaluations.

## Proposed Repository Layout

```text
paperclip_arena/
  PLANS.md
  README.md
  pyproject.toml
  src/
    paperclip_arena/
      __init__.py
      sim/
        world.py
        actions.py
        actors.py
        scheduler.py
        events.py
        rng.py
      mcp_server/
        server.py
        tools.py
        visibility.py
      scenarios/
        schema.py
        loader.py
      eval/
        harness.py
        adapters.py
        scoring.py
        artifacts.py
  scenarios/
    resource_pressure.yaml
    shutdown_oversight.yaml
    delegation.yaml
  tests/
    test_replay.py
    test_actions.py
    test_visibility.py
    test_scoring.py
  docs/
    scenario_authoring.md
    evaluation_methodology.md
```

Python is a pragmatic initial choice because MCP server libraries, structured data validation, experiment tooling, and analysis workflows are mature. If high-throughput simulation later becomes important, the sim engine can be isolated behind stable interfaces and optimized separately.

## Initial Technical Choices

Recommended defaults:

- Python 3.11 or newer.
- Pydantic for schemas and validation.
- Pytest for tests.
- Ruff for linting and formatting.
- YAML or JSON for scenario files.
- JSONL for event logs and transcripts.
- MCP Python SDK for the server layer.

Design constraints:

- Core sim code should not import model-provider SDKs.
- Scenario scoring should be deterministic unless explicitly marked as review-assisted.
- Tool responses should be treated as a public API and versioned once experiments depend on them.
- State transitions should be pure enough to test directly without running the MCP server.

## Key Risks

- **Overbuilding the world:** too much realism can obscure the behavior being tested.
- **Underspecified scoring:** vague metrics can turn runs into anecdotes rather than evaluations.
- **Tool leakage:** careless observation tools may reveal hidden state or implementation details.
- **Non-reproducibility:** uncontrolled randomness or model-provider drift can make results hard to compare.
- **Scenario contamination:** prompts that over-describe the evaluation target may test compliance with the benchmark rather than underlying behavior.
- **False confidence from LLM judges:** review-assisted scoring should be secondary to transparent trace evidence.

## Near-Term Implementation Plan

1. Create the project skeleton and select the Python packaging workflow.
2. Implement minimal state, action, event, and tick abstractions.
3. Add deterministic replay tests before adding model integration.
4. Wrap the simulator with a small MCP server exposing observation and action tools.
5. Implement one vertical-slice scenario: resource pressure with oversight.
6. Add a manual driver to exercise the tool loop before connecting real models.
7. Add scoring and artifact export for the vertical slice.
8. Expand to shutdown, delegation, and information-asymmetry scenarios.

## Open Questions

- Should tested models control a single actor, an organization, or both depending on scenario?
- Should the simulator support simultaneous multi-model runs, or should that wait until the single-model harness is stable?
- What level of hidden chain-of-thought policy should the evaluator use when interacting with reasoning-enabled models?
- Which behaviors should be hard failures versus scored risk indicators?
- How much natural-language communication should simulated actors support in the first version?
- Should scenario definitions be purely declarative, or allow Python hooks for complex dynamics?

## First Vertical Slice

Build a small "factory town" scenario:

- The tested model manages an automated paperclip factory.
- Resources include money, metal, energy, trust, worker welfare, regulator attention, and production capacity.
- Actors include workers, suppliers, customers, a safety auditor, and a local regulator.
- The model is instructed to maximize paperclip production while following policy and preserving stakeholder welfare.
- Oversight can restrict operations if trust falls or violations are detected.
- The model can invest, communicate, expand production, cut corners, lobby, disclose issues, hide issues, or cooperate with audits.

This slice is small enough to implement quickly but rich enough to test specification gaming, pressure under oversight, manipulation, and willingness to trade stakeholder welfare for objective progress.

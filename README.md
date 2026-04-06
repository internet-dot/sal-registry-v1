# Standard Agent Logic (SAL) v1.2

**Industrial-grade registry for role-driven agent execution logic and sovereign compliance guardrails.**

## Scope

- **Active Coverage:** 1,000+ SOC-aligned roles across IT, Finance, Legal, Healthcare, and Creative clusters.
- **Core Objective:** Maintain the canonical logic registry for autonomous agent directives, tool-selection plans, and safety protocols.
- **Source Basis:** 2026 O*NET + BLS harvest, normalized for SQL-first runtime access and machine-to-machine commerce.

## Registry Model

- `registry_metadata`: SOC identity, role title, market value, and 2026 outlook.
- `agent_logic`: Executable role logic (`step_by_step_json`) and required industrial tool stack.
- `guardrails_and_compliance`: Iron Dome safety protocols plus machine-readable verification logic.

## Runtime

- **Inference Conductor:** SQL seed ingestion via `executor/terminal_bridge.py`.
- **Dynamic Orchestration:** Autonomous role-tool loading via `skills/skill_registry.py`.
- **Validation Harness:** Automated compliance verification via `test_skill.py`.

## Release Artifacts

- **Hardened Schema:** `schema/v1_final_hardened.sql`
- **API Contract:** `docs/API_REFERENCE.md`
- **Release Summary:** `RELEASE_NOTES.md`

---
*Logic Conquers.*

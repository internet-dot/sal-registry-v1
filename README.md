# Standard Agent Logic (SAL) v1.2 — Open Public Standard

The Global DNS for Digital Labor. An open, federal-grade registry of 1,095 SOC-aligned AI agent role specifications — free to use, free to export, free to build on.

## What is SAL?

SAL is a public open-logic registry that maps every occupation in the U.S. Department of Labor's O\*NET/SOC taxonomy to a machine-executable agent specification. Each role includes:

- **Primary Directive** — the core objective of the agent role
- **Execution Steps** — step-by-step SAL Protocol for task completion
- **Toolbox Manifest** — required software capabilities and platforms
- **Compliance Guardrails** — safety protocols and regulatory standards

All 1,095 roles are fully accessible with no login, no paywall, and no API key required.

## Registry Model

| Table | Contents |
|-------|----------|
| `registry_metadata` | SOC identity, role title, market value, O\*NET outlook |
| `agent_logic` | Executable role logic (`step_by_step_json`) and required tool stack |
| `guardrails_and_compliance` | Safety protocols and machine-readable verification logic |

## MCP Export

Every role can be exported as an MCP-compliant JSON manifest (`MCP/SAL-v1.2` format) for direct integration into agentic frameworks. Bundle multiple roles into a Deployment Roster and export them all at once.

## Running Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app runs in **browse mode** (mock data) by default. Set `SUPABASE_URL` and `SUPABASE_KEY` in `.streamlit/secrets.toml` for live production data.

## How to Contribute to the Standard

SAL is an open protocol. We welcome contributions from the community:

- **New Role Specifications** — propose agent logic for SOC codes not yet covered
- **Guardrail Updates** — submit compliance standards or safety protocol additions
- **Toolbox Corrections** — update required capabilities as platforms evolve
- **Bug Reports** — flag inaccurate O\*NET mappings or broken execution steps

Contact: contribute@standardagentlogic.com

## Source Basis

- 2026 O\*NET + BLS occupational data harvest
- 22 SOC Major Divisions, 1,095 detailed occupations
- Normalized for SQL-first runtime access

## License

SAL Registry data is derived from public U.S. Department of Labor O\*NET data. The registry application and specification format are open for public use.

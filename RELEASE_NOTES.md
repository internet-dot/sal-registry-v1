# SAL Release Notes

---

## v1.2.0 — Open Public Standard
Date: 2026-04-06
Status: **LIVE — Open Standard, Zero Gates**
Branch: `sovereign-adoption-pivot`

### Architecture Pivot
SAL transitions from a gated product to an open public protocol.
All 1,095 SOC-aligned role specifications are now freely accessible
with no login, no paywall, and no API key required.

### What Changed

**Open Standard Pivot**
- Removed site password gate (SITE_PASSWORD block deleted)
- Removed freemium auth system (authenticated, daily_export_count, auth_provider)
- Removed server-side redaction (redacted placeholders, CTA card, blur CSS)
- Forced payment_verified=True — MCP export unlocked for all users
- Replaced Stripe checkout with optional "Support the Standard" donation link
- Updated CTA: "OPEN LOGIC FOR AI AGENTS" + "CONTRIBUTE TO THE STANDARD"
- Rewrote README as open public registry with contribution guide

**Landing Hero (Automated Mirror)**
- New _render_landing_hero() renders a random SOC role's full logic
  specification on first load — zero-click value demonstration
- Hourly rotation via UTC-seeded RNG (stable within session)
- Displays: role title, SOC code, primary directive, first 3 execution
  steps (SAL Protocol), toolbox pills (first 8)
- Massive blue CTA: "EXPLORE THE 1,095-ROLE REGISTRY" dismisses landing
- Auto-dismisses when user selects any role

**Mobile-First Responsive**
- Comprehensive @media (max-width: 768px) block (~250 lines CSS)
- Sovereign header: trio grid stacks to single column, seal 200px
- Touch targets: 48px minimum on all buttons
- Toolbox pills, guardrails, spec cards all wrap cleanly
- Sales floor tiles stack single-column
- Sidebar defaults collapsed

**Security Hardening**
- Removed debug Environment expander from sidebar
- All mobile font sizes above 0.5rem accessibility minimum
- Landing seal overflow:hidden enforced on mobile
- All user-facing strings escape()'d — zero XSS vectors
- No hardcoded secrets (all via st.secrets / os.getenv)

**Header: "PUBLIC ACCESS V1.2" badge** — green glow, top-left of sovereign header
**Footer:** SAL v1.2.0 | Open Public Standard | Federal-Grade Precision

### Deployment
- App: Streamlit Cloud (auto-deploys from main branch)
- Config: Set SUPABASE_URL + SUPABASE_KEY in secrets for live data
- Browse mode: Mock Global Registry active if no Supabase keys
- Optional: Set DONATE_LINK env var to enable "Support the Standard" button

---

## v1.0.2 — Production Handshake Complete
Date: 2026-03-31
Status: **LIVE — Secret-Aware Chassis Online**
Commit: `e00558b`

### What Changed
- Fixed `fetch_counts()` to use column-agnostic `select("*").limit(0)` count query,
  resolving PostgreSQL error 42703 caused by REST API column visibility mismatch.
- Added pre-flight credential check in `app.py`: app now renders a structured
  "System Offline" UI with remediation instructions if Supabase secrets are absent,
  instead of surfacing a raw Python traceback.
- Confirmed Streamlit Cloud secrets vault is bridged:
  `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, `SUPABASE_ANON_KEY` all resolving `True`.
- Live smoke test confirmed: zero errors, zero tracebacks, Role Lookup query path
  executes cleanly. Metrics read `0` pending SQL seed execution (expected — DB empty).

### Production Coordinates
- App: `https://sal-registry-v1-9ozcn4anauizepp4nbbrk6.streamlit.app`
- Repo: `https://github.com/StandardAgentLogic/sal-registry-v1`
- Supabase Project: `mykojfjfwgdaudkjmgke`

### Next Required Action (Data Ingestion Phase)
Run seed files 1–9 (IT + Finance + Legal clusters) in Supabase SQL Editor to
populate the registry. See `data/FINANCE_LEGAL_INGEST_NOTES.md` for execution order.

---

## v1.0.1 — Schema & Compliance Layer Complete
Date: 2026-03-31
Status: Production-ready baseline

## Highlights

- Completed 2026 O*NET/BLS role harvest for IT, Finance, and Legal clusters.
- Established SOC-keyed registry model for metadata, execution logic, and compliance guardrails.
- Promoted SQL registry to operational source of truth for agent runtime behavior.

## Data and Schema

- Seeded and validated role logic using JSONB payloads and array-based safety protocols.
- Added hardened schema target with explicit SOC foreign keys:
  - `schema/v1_final_hardened.sql`
- Maintained RLS service-role baseline for controlled backend execution.

## Runtime Transition

- Transitioned from scrape-first workflow to DB-backed execution workflow.
- Standardized ingestion path through `executor/terminal_bridge.py`.
- Standardized role resolution/loading through `skills/skill_registry.py`.

## Operational Outcome

- Registry now acts as canonical logic backend ("Source of Truth") for future agents.
- Future releases should append migrations only; no direct production drift.


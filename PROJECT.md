# DoW AI PM Builder Template

**Status**: Template / Scaffold
**Operating Model**: single-repository governed AI software factory

## Repository Operating Model

This repo is the authoritative template package. Each generated project contains deployable application source, governance state, decision records, verification evidence, handoff materials, agent identities, runtime packages, and orchestration logic in one repository.

## Corrected Factory Design

- 15 permanent accountable agents are always present.
- Security & Compliance Officer is mandatory for every generated project.
- 136 VoltAgent packages are specialization/capability packages mapped to accountable owners, not accountable peer agents.
- Factory-governance evidence applies to the AI-driven production method itself.
- Blank applicability forms list every ISO/IEC 42001, 27001 and 27701 control and who meets it. A control is claimed only with a record that proves it.
- ISO/IEC 27701 applies when the application handles personal information. Each project answers that at Gate 1.
- CMMC, FedRAMP, HIPAA, SOC 2, and similar frameworks are conditional product overlays, not universal baseline claims.

## Canonical Evidence Paths

- `.governance/` — formal gate, compliance, risk, standards, and override records.
- `docs/` — discovery, product, architecture, decision, handoff, and verification evidence.
- `.agent/` and `subagents/` — governed identity and runtime package source.
- `.codex/agents/` — generated runtime output; ignored by git unless project policy changes.

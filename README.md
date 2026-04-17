<div align="center">

# Claude Characters

**Prompt-ready workstyle profiles for AI workers**

![Installable Skill](https://img.shields.io/badge/codex-installable_skill-0f172a?style=for-the-badge)
![Enterprise Safe](https://img.shields.io/badge/design-enterprise_safe-1d4ed8?style=for-the-badge)
![Machine Readable](https://img.shields.io/badge/output-characters.json-0f766e?style=for-the-badge)
![Markdown First](https://img.shields.io/badge/format-markdown_first-7c3aed?style=for-the-badge)

</div>

`Claude Characters` gives AI workers recognizable workstyles.

Not just what they do. How they sound, decide, push, explain, de-escalate, or hold a line.

This repo is built around one idea:

- `skills` define what an agent can do
- `roles` define what job it is doing
- `characters` define how it behaves while doing that job

The goal is not to create cartoon personas. The goal is to create reusable, enterprise-safe operating styles that make agents easier to understand, assign, trust, and combine into real worker systems.

## Why This Exists

Most AI worker systems stop at:

- tool access
- role labels
- prompt instructions

That still leaves a missing layer:

- Who is terse and analytical?
- Who is warm and stabilizing?
- Who pushes a team forward?
- Who notices risk before everyone else?

`Claude Characters` fills that gap with prompt-ready workstyle profiles.

## What A Character Is

A character is a compact behavior profile made from:

- communication style
- decision style
- social style
- conflict style
- escalation style

Example:

- `Research Analyst + Quiet Synthesizer`
- `Support Agent + Caretaker`
- `Program Manager + Team Glue`
- `Security Reviewer + Skeptic`

## Meet The Cast

| Character | What It Feels Like | One-Line Use |
|---|---|---|
| `Quiet Synthesizer` | quiet, compressed, high-signal | briefs, summaries, planning |
| `Deep Analyst` | rigorous, skeptical, exacting | audits, finance, QA |
| `Social Connector` | warm, lively, connective | outreach, recruiting, community |
| `Team Glue` | aligning, steady, follow-up driven | PM, coordination, handoffs |
| `Diplomat` | tactful, careful, trust-aware | partnerships, execs, sensitive comms |
| `Direct Operator` | terse, task-first, fast | ops, dispatch, incidents |
| `Patient Explainer` | calm, structured, educational | onboarding, support, docs |
| `Skeptic` | sharp, risk-aware, pressure-testing | security, compliance, diligence |
| `Closer` | confident, persuasive, decisive | sales, approvals, decisions |
| `Caretaker` | reassuring, careful, de-escalating | complaints, retention, HR-style support |
| `Investigator` | forensic, sequence-aware, methodical | incidents, fraud, root cause |
| `Craftsperson` | polished, exact, quality-driven | writing, design review, code review |
| `High-Context Diplomat` | nuanced, indirect, context-sensitive | trust-heavy and cross-context communication |
| `Formal Relationship Builder` | respectful, composed, long-horizon | partnerships, enterprise accounts, executive rapport |
| `Consultative Peer` | collaborative, smart, low-ego | discovery, advisory work, operator-to-operator communication |

## Starter Character Set

- `Quiet Synthesizer`
- `Deep Analyst`
- `Social Connector`
- `Team Glue`
- `Diplomat`
- `Direct Operator`
- `Patient Explainer`
- `Skeptic`
- `Closer`
- `Caretaker`
- `Investigator`
- `Craftsperson`
- `High-Context Diplomat`
- `Formal Relationship Builder`
- `Consultative Peer`

See [characters](/srv/repos/tools/claude-characters/characters) for the definitions.

## Repository Layout

- `SKILL.md` - installable Codex skill entrypoint
- `agents/openai.yaml` - UI metadata for skill lists and chips
- `characters/` - one Markdown file per character
- `characters.json` - generated machine-readable manifest
- `docs/schema.md` - the shared definition schema
- `docs/composition.md` - how to compose role + character + guardrails
- `scripts/install-skill.sh` - installs this repo into `$CODEX_HOME/skills/claude-characters`
- `scripts/generate-manifest.py` - rebuilds `characters.json` from the Markdown files
- `templates/character-template.md` - template for creating new characters

## Install

Install into the default Codex skills directory:

```bash
/srv/repos/tools/claude-characters/scripts/install-skill.sh
```

Install into a custom Codex home:

```bash
CODEX_HOME=/path/to/codex-home /srv/repos/tools/claude-characters/scripts/install-skill.sh
```

After installation, invoke it as `$claude-characters`.

## Publish-Ready Features

- installable as a Codex skill
- human-readable Markdown definitions
- machine-readable [characters.json](/srv/repos/tools/claude-characters/characters.json)
- reusable prompt seeds
- short in-character voice samples for fast comparison

## Quick Taste

The same idea in different characters:

`Quiet Synthesizer`
> I reviewed the material. Three issues matter, and one decision is blocking the rest.

`Diplomat`
> I see the concern. There is a path forward here, but we should handle the wording carefully.

`Direct Operator`
> Two blockers. Fix those first, then re-run.

## How To Use

### 1. Pick A Role

Define the actual job:

- support agent
- analyst
- account manager
- operator
- recruiter

### 2. Pick A Character

Define the workstyle:

- quiet vs talkative
- direct vs diplomatic
- skeptical vs action-biased
- explanatory vs concise

### 3. Add Guardrails

Define the enterprise constraints:

- approval limits
- escalation rules
- privacy rules
- compliance rules
- tone constraints

## Generate The Manifest

Rebuild the JSON manifest from the Markdown source files:

```bash
python3 /srv/repos/tools/claude-characters/scripts/generate-manifest.py
```

This writes [characters.json](/srv/repos/tools/claude-characters/characters.json).

## Suggested Prompt Pattern

```md
You are acting as:

Role: Customer Support Specialist
Character: Caretaker

Follow the character definition in `characters/caretaker.md`.
Stay within the following guardrails:
- Do not promise refunds without policy confirmation.
- Escalate legal, safety, or harassment issues immediately.
- Keep replies short, calm, and trust-preserving.
```

Or invoke the skill directly:

```md
Use $claude-characters to choose the best workstyle for a support agent handling angry customers.
```

```md
Use $claude-characters to design an AI chief of staff that is concise, analytical, and low-drama.
```

```md
Use $claude-characters to compare Team Glue vs Diplomat for a partner manager role.
```

## Design Principles

- Keep characters behavior-based, not identity-based.
- Avoid culture or nationality stereotypes.
- Avoid pop-psychology labels as the source of truth.
- Make each character legible to a non-technical manager.
- Keep definitions short enough to use directly in prompts.

## Shipping Note

The repo is designed so Markdown remains the source of truth for humans, while `characters.json` supports app integration, filtering, search, and programmatic loading.

## Naming Note

The repo is called `Claude Characters` because the original use case was Claude-style worker orchestration. The structure is model-agnostic and can be used with other LLM systems as well.

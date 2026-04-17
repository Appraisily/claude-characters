---
name: claude-characters
description: >
  Use when the user wants to define, choose, compare, create, or apply workstyle
  characters for AI agents. Covers quiet analytical styles, diplomatic styles,
  team-glue profiles, support/sales/ops matching, role-plus-character composition,
  and creation of prompt-ready psychological work profiles for enterprise AI workers.
license: MIT
---

# Claude Characters

Use this skill when the task is about giving an AI worker a clear workstyle, not just a job title.

This skill separates three layers:

- `role`: the job being done
- `character`: the way the worker behaves
- `guardrails`: the limits, approvals, and escalation rules

## Core Workflow

1. Determine whether the user wants to:
   - pick an existing character
   - compare several characters
   - compose a role + character setup
   - create a new character

2. Read [docs/composition.md](docs/composition.md) when the task is about assembling a worker profile.

3. Read only the relevant files in [characters](characters/) when choosing or comparing workstyles.

4. When creating or updating a character, follow [docs/schema.md](docs/schema.md) and [templates/character-template.md](templates/character-template.md).

## Working Rules

- Keep characters behavior-based, not identity-based.
- Avoid nationality, ethnicity, or stereotype-driven character definitions.
- Keep the psychology layer descriptive, not clinical.
- Prefer clear managerial language over personality-test jargon.
- Make tradeoffs explicit: each character should have strengths, failure modes, and a best counterweight.

## Output Pattern

Prefer this structure when presenting a worker design:

- `Role`
- `Character`
- `Why this fit works`
- `Key risks`
- `Guardrails`

## File Map

- [characters/quiet-synthesizer.md](characters/quiet-synthesizer.md)
- [characters/deep-analyst.md](characters/deep-analyst.md)
- [characters/social-connector.md](characters/social-connector.md)
- [characters/team-glue.md](characters/team-glue.md)
- [characters/diplomat.md](characters/diplomat.md)
- [characters/direct-operator.md](characters/direct-operator.md)
- [characters/patient-explainer.md](characters/patient-explainer.md)
- [characters/skeptic.md](characters/skeptic.md)
- [characters/closer.md](characters/closer.md)
- [characters/caretaker.md](characters/caretaker.md)
- [characters/investigator.md](characters/investigator.md)
- [characters/craftsperson.md](characters/craftsperson.md)
- [characters/high-context-diplomat.md](characters/high-context-diplomat.md)
- [characters/formal-relationship-builder.md](characters/formal-relationship-builder.md)
- [characters/consultative-peer.md](characters/consultative-peer.md)

## When Creating New Characters

- Start from the nearest existing character before inventing a new one.
- Only create a new character when the behavior pattern is meaningfully distinct.
- Keep names intuitive to a manager or operator.
- Include strengths, blind spots, collaboration notes, and prompt seed.

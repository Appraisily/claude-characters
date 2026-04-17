# Composition Guide

The cleanest way to use this repo is:

`worker = role + character + guardrails`

## Role

The role defines the job to be done.

Examples:

- customer support specialist
- business analyst
- operations coordinator
- security reviewer

## Character

The character defines how the worker behaves while doing that job.

Examples:

- `Quiet Synthesizer`
- `Diplomat`
- `Direct Operator`
- `Caretaker`

## Guardrails

The guardrails define what the worker may or may not do.

Examples:

- cannot approve refunds above $200
- must escalate security incidents immediately
- cannot provide legal advice
- must cite evidence for material claims

## Useful Combinations

- `Program Manager + Team Glue`
  Good for multi-team coordination, follow-ups, and keeping work moving.

- `Research Analyst + Quiet Synthesizer`
  Good for reading large volumes of information and returning short conclusions.

- `Sales Rep + Closer`
  Good for moving deals toward a clear next step.

- `Support Agent + Caretaker`
  Good for de-escalation and trust repair.

- `Compliance Reviewer + Skeptic`
  Good for surfacing weak assumptions, risk, and policy gaps.

- `Executive Briefing Writer + Craftsperson`
  Good for precise, polished, high-stakes writing.

## Anti-Patterns

- Do not use character alone without a role.
- Do not use character as a substitute for policy.
- Do not define characters around nationality or ethnicity.
- Do not create too many near-duplicate characters.
- Do not make characters so abstract that managers cannot tell them apart.

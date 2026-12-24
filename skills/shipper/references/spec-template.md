# Required contents of each file

Write for a reader who has only this folder. Define terms, avoid references to
the conversation, and use one name for each thing throughout. Leave out a
section only after stating why it does not apply.

## SPEC.md (master document)

Put `Status: Ready to build` or `Status: Blocked` and the reasons under the title.

1. **What this is:** the product, its users and its main job, in one paragraph.
2. **How to use this folder:** reading order, with a link to every other file.
3. **Which source wins:** the PRD decides behavior. `design.md` and the prototype
   decide appearance. `architecture.md` decides technical contracts. If two still
   conflict, follow the PRD and report the conflict. The prototype is a
   reference: do not copy its fake services or storage into production.
4. **v1 at a glance:** what is in, and what is deliberately out.
5. **Glossary:** each product term with one definition.
6. **Key decisions and assumptions:** the ones a builder must not change, linked
   to `decisions.md`.
7. **Building it:** where to start, the rules for each step, and what "done"
   means for v1.
8. **Open items:** what is unknown, what it blocks, and who can resolve it.

## docs/ux-paths/catalog.md

`ux-walker` and `ux-flow` read this file, so keep the format exactly. It holds
v1 stories only.

```markdown
# UX Path Catalog: {Product}

Generated: {date}
Total Stories: {count}

## Coverage Matrix

| Feature Area | Stories | Gaps |
|---|---|---|

## Story Dependency Graph
{which stories must happen before others}

## All Stories

## STORY-001: {Title}

**Type**: short | medium | long
**Topic**: {feature area}
**Persona**: {who}
**Goal**: {what they want, and why}
**Preconditions**: {required state}
**Ideal path**: {fewest plausible steps, as a number, with one line of reasoning}
**Alternate paths**: {other routes to the same goal, or "none found"}

### Steps
1. {Action} → {Expected result}

### Variations
- {Variation}: {what changes}

### Edge Cases
- {Case}: {what happens}

## Redundancy Candidates
- {goals with several routes, information shown in several places, or "none found"}

## Gaps & Recommendations
```

## prd.md

- Problem, goals, non-goals, and success measures with how each is measured
- Roles, and a permission table: role by action
- Views, each under a heading: `### VIEW-01: {Name}`. Give its purpose, how users
  reach it, its content, actions, states (empty, loading, error, denied, long
  content), responsive behavior, exact copy for important text, and its mockup.
- Requirements, each under a heading: `### REQ-001: {Name}`. Each states one
  testable behavior with its validation rules, limits and failure behavior.
- Tests, each under a heading: `### TEST-001: {Name}`, as given, when, then.
  Include failure and recovery cases.
- Notifications, emails, billing, settings, account deletion and data export
- Quality targets: performance, accessibility, supported browsers and devices,
  languages, availability
- Analytics: event name, trigger, properties, and the question it answers

## architecture.md

- System diagram and the main request flows
- Stack: each choice, the best alternative, and why it lost
- Data model: entities, fields, types, constraints, indexes, retention, deletion
- Contracts: each endpoint, event or job with input, output, errors and auth
- External services: purpose, limits, cost with a source link, behavior on failure
- Authentication, authorization, secrets, and the main abuse cases
- Concurrency, retries, idempotency and background work
- Environments, configuration variables (names only), deployment and rollback
- Logs, metrics, alerts, backups and expected running cost
- Test strategy and repository layout

## build-plan.md

Order the steps so that each one leaves the product working. Give each a heading:

```markdown
### STEP-01: {Outcome}

**Depends on**: none
**Requirements**: REQ-001, REQ-004
**Views**: VIEW-01
**Build**: {what to create or change, with interfaces that later steps rely on}
**Leave out**: {what belongs to a later step}
**Proof**: {tests to pass, and the command or observation that shows it works}
```

State which steps can run in parallel, and what a person must supply, such as
accounts, keys and domains, with the step that first needs each.

## trace.csv

Exactly one row for each v1 story. Each requirement in a row must also be listed
under **Requirements** in one of that row's build steps. Separate several IDs with semicolons. Use `ALL` as
the story for work that serves the whole product, such as setup or security. The
views cell may be empty only in `ALL` rows.

```csv
story,views,requirements,tests,steps
STORY-001,VIEW-01;VIEW-02,REQ-001;REQ-002,TEST-001,STEP-02
ALL,,REQ-030,TEST-041,STEP-01
```

## decisions.md

| # | Question | Options considered | Choice | Decided by | Why |
|---|---|---|---|---|---|

"Decided by" is `user`, `evidence` (with a link) or `assumption`. Order
assumptions by how much it would cost to be wrong.

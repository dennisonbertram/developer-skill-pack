---
name: shipper
description: "Turn a product idea into a complete, build-ready spec that any agent can implement without asking questions: researched user stories, adversarial story review, scope, mockups, a working prototype, UX-tested fixes, PRD, architecture, build plan and acceptance tests, tied together by one master document. Asks the user about anything open to more than one interpretation. Use when asked to 'run shipper', 'spec this product', 'turn this idea into a spec', 'write a full PRD with a prototype', 'plan this product end to end', or invoked as /shipper <idea>. Not for building the production app, or for committing, opening PRs or deploying."
version: 0.1.0
user_invocable: true
---

# Shipper: idea in, build-ready spec out

Shipper produces a folder that a different agent, with no access to this
conversation, can build the product from. It does not build the production app.

The run is done when a fresh agent reads the folder and finds nothing important
that it would have to guess (step 10).

## Usage

```
/shipper <idea> [--auto] [--approve] [--out DIR]
```

| Option | Default | Effect |
|---|---|---|
| `--auto` | off | Ask nothing at any step. Take the recommended reading of every ambiguity and record it as an assumption. |
| `--approve` | off | Also pause for approval of the brief and scope (end of step 5), the design direction (step 6) and the prototype (end of step 8). |
| `--out DIR` | `~/develop/product-specs/<slug>` if `~/develop` exists, otherwise `~/product-specs/<slug>` | Where the spec folder goes. |

By default Shipper asks questions but never waits for approval. Asking resolves
what the user means. It is not a request for permission to continue.

`--auto` overrides every instruction to ask or wait, here and in the skills and
subagents Shipper uses. If something needs a person, such as a login, record it
as an open item and continue with the rest. If `--auto` and `--approve` are given
together, or there is no idea, say so and stop.

**Choosing the folder.** If it does not exist or is empty, create it. If it holds
a `state.md` whose first line is `# Shipper run`, resume from the first
unfinished step. If it holds anything else, leave it alone and use a new sibling
folder with a number added.

## Rules for the whole run

- **Run in the main session.** Subagents cannot ask the user questions, and the
  UX skills start their own subagents. Delegate research, reviews and mechanical
  work. Set each subagent's model explicitly to a cheaper one where the host
  allows it. Keep scope, design and final judgment here.
- **Files are the memory.** After each step, update `state.md` with the step,
  its result and the next action, then commit. Reviewers get file paths.
- **Record every decision once**, in `decisions.md`: the question, the options,
  the choice, who made it (user, evidence, or Shipper's assumption) and why.
- **Do not invent facts.** Market numbers, quotes, prices and API limits need a
  source link. Mark unknown facts `TBD` and say who or what can resolve them.
- **IDs never change once assigned.** `STORY-001` (user story), `VIEW-01` (a
  screen, command or endpoint group), `REQ-001` (requirement), `TEST-001`
  (acceptance test), `STEP-01` (build step). Define each one in a heading, such
  as `### REQ-001: Reset a password`.
- **Limit loops.** Each review has at most two fix rounds. After that, list what
  remains in `decisions.md` and move on.
- **Stay local.** The folder is its own git repository with no remote. Write only
  inside it, and run its git commands as `git -C <spec folder>`. Do not file
  issues, push, deploy or buy anything. Prototype integrations are fakes.

## Folder

```
<slug>/
├── SPEC.md            master document: start here
├── brief.md           problem, users, value, success measures, v1 summary
├── research.md        findings with source links
├── scope.md           v1, later, and rejected stories, with reasons
├── decisions.md       decisions, answered ambiguities, assumptions, open items
├── design.md          chosen direction, tokens, components, content rules
├── prd.md             VIEW, REQ and TEST definitions
├── architecture.md    stack, data, contracts, security, operations
├── build-plan.md      ordered STEP definitions
├── trace.csv          story → views → requirements → tests → steps
├── state.md           run progress
├── mockups/           direction options and per-view images
├── prototype/         working prototype and how to run it
└── docs/              ux-paths/catalog.md and UX review output
```

Read [references/spec-template.md](references/spec-template.md) before writing
any of these files. It lists the required contents of each one.

## The steps

### 1. Intake

Create the folder, its git repository and `state.md` (first line `# Shipper run`). If the idea extends an existing product,
read that repository for context, but keep the output in the separate folder.
Record its path and commit.

Ask only what would change the product and cannot be found by research: who it
is for, the job it does, hard constraints (platform, stack, budget, deadline),
and what success looks like. Use the host's structured question tool, at most
four questions, each with concrete options and the recommended one first. Skip
anything the user already said.

### 2. Research

Run parallel subagents where the threads are independent:

- **Users and problem:** what people do today, and where it fails them.
- **Competitors:** two to four comparable products, what they do well and badly.
- **Feasibility:** the APIs, platforms, data and rules the idea depends on. Read
  the official documentation for limits, cost and access.

Write `research.md`. If something makes the idea unworkable as stated, tell the
user now, with the closest version that works.

### 3. Stories, adversarial review, and scope

1. Draft the stories in `docs/ux-paths/catalog.md`, in the catalog format in
   [references/spec-template.md](references/spec-template.md). Do not run
   `ux-paths`: it derives stories from existing code, and there is none yet.
2. Start these reviewers in parallel. Each gets the idea, the research and the
   catalog, and returns specific additions or removals with reasons:
   - **Missing users:** other roles, invited users, admins, support staff.
   - **Lifecycle:** first use, return after a month, upgrade, export, leaving.
   - **Failure and abuse:** errors, lost connection, bad data, hostile users.
   - **Skeptic:** which stories to cut, merge or postpone, and whether v1 still
     does the main job without them.
3. Merge the results yourself. Put every story in v1, later or rejected in
   `scope.md`, with a reason. The catalog keeps **only v1 stories**, because the
   UX skills walk everything in it.

### 4. Brief and riskiest assumptions

Write `brief.md`. Then list the technical assumptions that would force a product
change if they were false, and test the worst ones cheaply: read the docs, or
write a throwaway script that uses no paid service. Draft the outline of
`architecture.md` from what you learn.

### 5. Interpretation check

This step finds the places where the user, Shipper and a future builder could
read the same words differently.

1. Give the user's original request, their answers and `brief.md` to three fresh
   subagents. Do not tell them your suspicions. Each independently writes down
   what the product does, walks through the main journey, defines the key terms,
   and lists each point where it had to choose between readings.
2. Compare the three with each other and with your own understanding. A real
   ambiguity is a point where they differ, or where one says it had to choose.
   Add the ones you already suspect. Common sources: words such as "user",
   "team", "share", "real time" and "simple"; who can see or change what; what
   happens automatically; what is counted or charged; and what is out of scope.
3. Sort them:
   - **Changes what users get, is expensive to reverse, or contradicts something
     the user said:** ask.
   - **Has an obvious default or is a routine engineering choice:** decide, and
     record it as an assumption.
4. Ask with the structured question tool. Each question quotes or names the
   unclear part, offers the competing readings as options, says what each would
   change in the product, and puts the recommendation first. For example:

   > You said "teams can share boards". Who can open a shared board?
   > - Members of the team only (recommended): needs invitations, no public pages
   > - Anyone with the link: no sign-in to view, needs link revocation
   > - Both: the owner chooses for each board, adds a sharing settings view

   Group questions up to the tool's limit, most consequential first. Ask a
   second batch only if those answers matter as much. Never pad the list, and if
   there are no real ambiguities, say so and continue.
5. Write the answers into `decisions.md`, then correct the brief, scope and
   catalog so that the text now has only one reading.

Later steps can uncover new ambiguities. Apply the same sorting, collect them,
and ask at the end of step 8 or 10 rather than interrupting for each one.

With `--auto`, ask nothing and record every choice as an assumption.
With `--approve`, show the brief and scope here and wait.

### 6. Design direction and mockups

Create two or three clearly different directions for the one or two most
important views, as local HTML using realistic content. Pick the one that best
serves the main journey and record why. With `--approve`, let the user pick.

Write `design.md` with its tokens, components and content rules, then mock up
every v1 view. If the user has a brand or design system, use that and explore
layout only.

### 7. Prototype

Build the smallest thing that lets a person complete **every v1 story**. Use
plain HTML, CSS and JavaScript unless the product needs more. Keep data in
memory or browser storage, seed it realistically, and fake external services in
one place. Make empty, loading, error, permission-denied and long-content states
reachable, and document how. Write `prototype/README.md` with the run command,
the URL, each state and everything that is faked.

Before continuing, open it in a browser, complete the main journey, and check
the console for errors.

### 8. UX review and fixes

Run every review as **report only**, then fix once from a single list, so that
the tools do not make conflicting changes. Run them from the spec folder, against
the prototype's URL, in this order:

| Review | How to run it here |
|---|---|
| `ux-walker` | Walk all stories with `--full`. Its planning agent is read-only, so have it return the walk plan and write `walk-plan.json` yourself. Stop after the findings: skip its fix agents, GitHub issues and merges (its steps 2c, 2d and phase 3). |
| `ux-flow` | Pass `--no-issues`. |
| `ux-visual` | Pass `--no-implement --no-second-opinion`. The second flag avoids paid external models, but its inspectors do not see the flag: delete the "Second opinions" item from each inspector prompt, and use only its internal judges. |
| `naive-explorer` agent | One run per main job, with a goal, a persona, the URL, its own browser session name, and an output path in `docs/naive-explorer/`. Never give it steps, the spec or the code. Tell it to install nothing. |

If one is not installed, have a fresh subagent do the same job in a browser and
say so in the final report.

Merge the findings into `docs/findings.md`: source, story, severity, decision
(fix, reject with a reason, or later) and result. Fix every accepted finding,
in the shared tokens or component where possible. Update the catalog, mockups
and design file when behavior or appearance changes.

Then start fresh adversarial reviewers with two questions. Can each v1 story be
completed in the prototype, with evidence? What is still missing, confusing or
unnecessary? Fix what holds up, and re-check only what changed.

Ask any product questions collected since step 5. With `--approve`, show the
prototype and wait. Put every change that results into the prototype, catalog,
mockups and brief, then walk the affected stories again.

Finish with `pixel-perfect` on every view, at every supported width and in every
state. It comes last because earlier changes move the layout. It fixes what it
finds directly, but the limit of two rounds applies here too.

### 9. Write the spec

Complete `prd.md`, `architecture.md`, `build-plan.md`, `trace.csv` and `SPEC.md`
from the template. Three points matter most:

- **The prototype hides a lot.** Specify permissions, validation, limits,
  concurrency, retries, data lifecycle, security, performance targets,
  accessibility, analytics and operations, or state why one does not apply.
- **Architecture choices need reasons.** For each, give the choice, the best
  alternative, and why it lost. Prefer boring technology and the user's existing
  stack. Check versions and limits against current documentation.
- **Each build step is one reviewable pull request**, with its dependencies, its
  requirements, and a command or observation that proves it works. The first
  step produces something that runs from end to end.

Then run the consistency check, and fix everything it reports:

```bash
python3 {SKILL_DIR}/scripts/check_spec.py <spec folder>
```

### 10. Handoff test

Give a fresh subagent only the folder path, and this request:

> You will build this product, and you cannot contact the authors. Read SPEC.md
> and what it links to. Do not write code. For each build step, list every
> decision you would have to guess, every contradiction, and everything missing.
> Give the file and section, and mark each item as blocking, likely to cause the
> wrong product, or minor.

Start a second one that only does the first build step on paper: files, schema,
interfaces and tests. Where its answer differs from what you intended, the spec
is unclear.

Fix all blocking and wrong-product items. If one is a product decision, sort it
as in step 5 and ask the user if needed. Repeat with new subagents, at most twice
in total. If an answer changes behavior or appearance, update the prototype,
catalog and mockups too, and walk the affected stories again.

Anything left goes under "Open items" in `SPEC.md`. Set the status at the top of
`SPEC.md` to `Ready to build`, or to `Blocked` with the reasons if any blocking
or wrong-product item remains.

### 11. Deliver

Run the consistency check once more if files changed, and commit. Save or back
up the folder as the user's instructions require. Open `SPEC.md` and the
prototype, and reveal the folder. Leave the prototype's server running if it
needs one, and say how to stop it. Stop everything else you started.

Report, in plain words:

- whether the spec is ready to build or blocked, and by what
- what the product is, and what v1 includes and leaves out
- where the folder is, and the command that runs the prototype
- the assumptions Shipper made that the user is most likely to disagree with
- the handoff test result, and what is still open or was not checked
- if it is ready, the instruction to give the building agent: `Read SPEC.md and build STEP-01.`

## Products without a graphical interface

For a CLI, API or library, a VIEW is a command, endpoint group or public module.
Mockups become example sessions or request and response pairs. The prototype is a
stub that returns realistic output. In step 8, replace the UX skills with fresh
subagents who get a goal and the user-facing help text, and try to finish the
job. Wherever a step mentions a browser, run the stub in a terminal instead. For
a native app, use a web prototype for flow, and specify platform
behavior such as windows, menus, permissions and gestures in the PRD.

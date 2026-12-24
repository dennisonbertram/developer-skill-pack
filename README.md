# Developer Skill Pack

**A complete development toolkit for AI-assisted coding — UX testing, multi-agent coordination, TDD workflow, GitHub templates, research spikes, and repo scaffolding.**

Works with **Claude Code** and **OpenAI Codex CLI**.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## What's Inside

### UX Testing (from [ux-toolkit](https://github.com/dennisonbertram/ux-toolkit))

Two parallel tracks: the original three skills drive a **web app** through a real
browser; the `-native` three drive a **native macOS app** through its accessibility
tree. They share the story schema, the UX rubric, and the triage rules, so a
catalog and a set of findings mean the same thing on either side.

| Skill | Description |
|-------|-------------|
| **ux-paths** | Generate exhaustive user journey stories by analyzing the codebase. Produces short, medium, and long stories with a swarm of parallel sub-agents. Records each story's ideal path length and alternate routes, plus a redundancy-candidates map. |
| **ux-walker** | Walk the UX story catalog through a real browser, testing each journey for correctness, visual quality, and UX excellence. Inspects every screenshot visually, measures alignment/spacing/wrap defects with a geometry-audit script, and logs flow friction per story. Auto-fixes small issues, files GitHub issues for larger ones. |
| **ux-flow** | Critique the app for simplicity, clarity, and redundancy. Per-journey friction scorecards ("how could this be simpler?"), cross-journey redundancy hunting (duplicate paths/info/features), and visual-hierarchy/IA audit. Files ranked simplification proposals as `needs-design` issues. |
| **ux-visual** | Exhaustive visual and hands-on design critique of every component, page and layout. Screenshots and measures each surface at desktop and phone widths, interacts with it, judges density, whitespace, clarity and standards, then has competing solution designers propose fixes, picks the winner, implements it in the design system, and verifies it with tests and fresh screenshots. |
| **ux-auto-improve** | Improve one app section per round, in a loop: a cheap reviewer critiques UX, DRY, modularity, speed and reliability; Opus or Fable judges the proposals for user experience and argues against them; cheap implementers build the survivors in parallel with regression tests; the lead tests and merges; each improvement gets a narrated before/after walkthrough video (or clear illustrations for code-only changes). |
| **ux-paths-native** | Native (macOS/iOS) counterpart of ux-paths. Same swarm and story schema, but discovers the app's surface from `WindowGroup`, `NavigationSplitView`, sheets, menu bar commands and keyboard shortcuts instead of routes. Adds stories for first launch, permission prompts, window behaviour, and keyboard-only operation. |
| **ux-walker-native** | Native counterpart of ux-walker. Drives a running Mac app through its accessibility tree with the bundled `nativeui` driver: element snapshots, click/type/keystroke, window-scoped screenshots, and a geometry audit computed from element frames. Adds keyboard-reachability, menu-bar, dark-mode and VoiceOver-label checks. Requires a one-time Accessibility permission grant. |
| **ux-flow-native** | Native counterpart of ux-flow. Counts friction in clicks, keystrokes, window transitions and mouse travel; hunts redundancy across window, sidebar, toolbar, menu bar, context menus and settings — while recognising that menu-bar/toolbar/shortcut triples are platform convention, not duplication. Produces a platform report card. |
| **walk-the-issues** | Groom all open GitHub issues, then loop through them — branching, researching, implementing with swarms, testing, and creating PRs until all issues are complete. |
| **deploy-check** | Instrument a frontend with version fingerprinting (meta tag + `/__version` endpoint) so LLM-based testing can verify the correct build is deployed before walking. |

### Coordination (from [claude-coordinator](https://github.com/dennisonbertram/claude-coordinator))

| Skill | Description |
|-------|-------------|
| **coordinator** | Pure-delegation control plane with a 10-phase state machine. Plans, delegates, reviews, and learns. 14 specialized agents with JSON Schema output contracts. |
| **issue-groomer** | Autonomous backlog groomer. Claims open status-less issues, researches each deeply (codebase + product docs + external APIs), fills the target repo's issue template exhaustively, and applies `status:ready` (clear path) or `status:blocked` (exhaustively groomed, path-decision needed). Loops; WATCH mode re-checks every `poll_interval`. Sequential v1 — one instance per repo. |
| **issue-implementer** | Autonomous backlog agent. Claims `status:ready` issues, drives each to a tested PR (red → green → regression commits), then loops until the backlog is clear or a stop condition trips. Sequential v1 — one instance per repo. |
| **mine-transcripts** | Sweep sub-agent JSONL transcripts for novel learnings and promote the strongest to durable docs. Parallel mining with dedupe baseline. |
| **chief** | Turns one Claude Code session into a chief that coordinates your other local sessions: shows a board of what each is doing, surfaces the questions they are blocked on, relays your answers, delegates big work to other sessions, and sends a notification when something needs you. |

#### chief

Run `/chief` in one session and it coordinates the others. It reads the sessions
listed in `~/.claude/sessions`, reads a blocked session's screen to show you its
question, and sends your answer back as key presses. Big tasks go to another
session through `SendMessage`. `skills/chief/bin/chief` is the helper script; it
needs `jq` and either `cmux` or `tmux` (sessions in other terminals cannot be
read). Notifications use `cmux notify`, which returns you to the chief tab on
click, and fall back to `osascript` without that.

Suggested permissions: allowlist only `chief list|screen|watch|label|notify`; leave
`chief keys`, `chief type` and `chief launch` to prompt each time.

### Development Process (from [partyline](https://github.com/dennisonbertram/partyline) + [synthetix](https://github.com/dennisonbertram/synthetix))

| Skill | Description |
|-------|-------------|
| **shipper** | Turn an idea into a spec that any agent can build from: research, adversarially reviewed user stories, scope, mockups, a working prototype tested with the UX skills, PRD, architecture and build steps. Asks about anything open to more than one interpretation, then tests the result on a fresh agent. Run `/shipper <idea>`; add `--auto` for no questions or `--approve` for approval pauses. |
| **setup-repo** | Scaffold a repo with GitHub issue templates, PR template, TDD hooks, process docs, and CI configuration. |
| **debug** | Deterministic 7-phase debugging workflow — symptom capture through regression test commit. |
| **regression-guard** | Post-fix test-coverage analysis — generates unit and regression tests, audits how the bug could have been caught earlier. |
| **research-spike** | Time-boxed research with Context7 integration — produces structured findings in `docs/research/`. |

### Web

| Skill | Description |
|-------|-------------|
| **free-web-search** | Free web search for agents over MCP, with no sign-in and no API key. Uses a `web_search` tool when installed, otherwise a bundled `curl` script, and offers the one-line MCP install for Claude Code, Codex, or Cursor. Results are treated as untrusted and cited by URL. |

### Hooks

| Hook | Event | Description |
|------|-------|-------------|
| **tdd-reminder** | PreToolUse (Edit/Write) | Warns when modifying `src/` without a failing test first |
| **session-start** | SessionStart | Announces TDD-first requirement |

---

## Launcher shortcuts (claude-groom / claude-implement)

`claude-groom` and `claude-implement` are shell shortcuts that invoke `cco`
(the Claude Code sandbox wrapper) with the correct Gamut proxy settings and
agent names — no flags to remember, no token in any script.

### How it works

Both names are symlinks to `bin/claude-coord` in this repo. The script reads
your Gamut auth token at runtime from one of two secure locations (never
hardcoded), maps its invocation name to the right agent, and `exec`s `cco`.

### Install the symlinks

```bash
mkdir -p ~/.local/bin ~/.config/cco-gamut
chmod 700 ~/.config/cco-gamut
ln -sf /path/to/developer-skill-pack/bin/claude-coord ~/.local/bin/claude-groom
ln -sf /path/to/developer-skill-pack/bin/claude-coord ~/.local/bin/claude-implement
```

Replace `/path/to/developer-skill-pack` with the absolute path where you cloned
this repo (e.g. `/Users/you/develop/developer-skill-pack`).

Make sure `~/.local/bin` is on your PATH. Add to `~/.zshrc` if needed:

```bash
export PATH="$HOME/.local/bin:$PATH"
```

### Provide your token securely (after rotating any old token)

**Option 1 — environment variable (per-session or in your shell profile):**

```bash
export GAMUT_AUTH_TOKEN='<your-rotated-token>'
```

**Option 2 — token file (persists across sessions):**

```bash
echo '<your-rotated-token>' > ~/.config/cco-gamut/token
chmod 600 ~/.config/cco-gamut/token
```

The token is read at runtime. It is never written into any script or committed
to this repo. The test suite (`test/launcher.test.sh`) will fail if a token
literal ever appears in `bin/claude-coord`.

### Usage

Run from inside the target repo (agents operate on the current working
directory unless you pass `target_repo`):

```bash
# Groom the issue backlog (all open status-less issues)
claude-groom

# Cautious first run (one issue only)
claude-groom -p "max_issues_per_run=1"

# Work the backlog to tested PRs
claude-implement

# One issue only
claude-implement -p "max_issues_per_run=1"
```

Any extra arguments are forwarded directly to `cco`.

### User-scope agent requirement

`claude-groom` uses `--agent issue-groomer` and `claude-implement` uses
`--agent issue-implementer`. These agents must be installed at user scope
(`~/.claude/agents/`) — install them with:

```bash
npx skills add dennisonbertram/developer-skill-pack
```

Or use the plugin-namespaced form by editing `bin/claude-coord` to pass
`--agent developer-skill-pack:issue-groomer` (after `claude plugin install`).

---

## Installation

### Install as a Claude Code plugin (agents + skills)

The plugin installs all 20 coordinator agents as `developer-skill-pack:` namespaced subagents plus all skills. Use this path if you want `--agent developer-skill-pack:issue-groomer` style dispatch and persistent plugin management.

**Step 1 — Add this repo as a marketplace source (one-time per machine):**

```bash
claude plugin marketplace add dennisonbertram/developer-skill-pack
```

**Step 2 — Install the plugin:**

```bash
claude plugin install developer-skill-pack@developer-skill-pack
```

**Use the namespaced agents:**

```bash
# Groom the issue backlog
claude --agent developer-skill-pack:issue-groomer -p "groom all open issues"

# Work the backlog to tested PRs
claude --agent developer-skill-pack:issue-implementer

# Run the coordinator control plane
claude --agent developer-skill-pack:coordinator -p "plan the sprint"

# Other agents: worker, reviewer, planner, briefer, researcher, scribe,
# distiller, knowledge-packager, learning-extractor, system-tester,
# ui-tester, ux-tester, worker-investigation, worker-refactor, worker-test,
# evidence-auditor, intent-validator
```

Note: user-scope agents in `~/.claude/agents/` take precedence over plugin agents. If you have any of these agents installed at user scope (e.g. via `npx skills add`), use the namespaced form `developer-skill-pack:agent-name` to invoke the plugin version explicitly.

**Local session-only load (no install required):**

```bash
claude --plugin-dir /path/to/developer-skill-pack --agent developer-skill-pack:issue-groomer -p "say READY"
```

### Install skills only via npx skills (recommended for most users)

```bash
npx skills add dennisonbertram/developer-skill-pack
```

Or install specific skills:

```bash
npx skills add dennisonbertram/developer-skill-pack --skill coordinator debug setup-repo
```

This installs skills (invoked as `/skill-name`) and copies the coordinator agent .md files to your user-scope `~/.claude/agents/` as unnamespaced agents. Use this path for the simplest setup. To use agents after skills install:

```bash
# Unnamespaced (from user scope after npx skills install)
claude --agent issue-groomer

# Namespaced (only available after plugin install)
claude --agent developer-skill-pack:issue-groomer
```

### OpenAI Codex CLI

```bash
# Clone and copy skills to your project
git clone https://github.com/dennisonbertram/developer-skill-pack
cp -r developer-skill-pack/skills/ .agents/skills/
cp developer-skill-pack/codex/AGENTS.md AGENTS.md
cp developer-skill-pack/codex/config.toml .codex/config.toml
cp developer-skill-pack/hooks/ .codex/hooks/
```

### Manual (any agent)

```bash
git clone https://github.com/dennisonbertram/developer-skill-pack
# Copy skills/ to your agent's skill directory
# Copy hooks/ for TDD enforcement
# Copy docs/process/ for development workflow documentation
```

---

## Quick Start

### 1. Scaffold a new repo

```
/setup-repo
```

Creates GitHub issue templates, PR template, hooks, and process docs.

### 2. Plan and coordinate work

```
/coordinator
```

Enters the 10-phase state machine: intake → plan → delegate → integrate → review → test → validate → close.

### 3. Groom the backlog

```
--agent issue-groomer
```

Claims open status-less issues one at a time → researches each deeply → fills the issue template exhaustively → applies `status:ready` or `status:blocked` → loops until the backlog is groomed (or `max_issues_per_run` is reached). Unattended after invocation. See the [issue-groomer runbook](skills/coordinator/docs/issue-groomer-runbook.md) for preconditions, label setup, stop conditions, and first-run guidance.

### 4. Work the backlog autonomously

```
--agent issue-implementer
```

Claims `status:ready` issues one at a time → TDD implementation → tested PR → loops until the backlog is clear (or `max_issues_per_run` is reached). Unattended after invocation. See the [issue-implementer runbook](skills/coordinator/docs/issue-implementer-runbook.md) for preconditions, label setup, stop conditions, and first-run guidance.

### 5. Generate UX stories

```
/ux-paths
```

Analyzes the codebase and produces a catalog of user journey stories.

### 6. Add deploy verification to a frontend

```
/deploy-check --install
```

Instruments the app with a `<meta name="build-version">` tag and a `/__version` JSON endpoint so ux-walker can confirm the correct build is deployed before testing.

### 7. Walk the stories through a browser

```
/ux-walker http://localhost:3000
```

Tests each story for correctness, visual quality, and UX excellence. Every screenshot is visually inspected, alignment/spacing/wrap defects are measured with a geometry-audit script, and flow friction is logged per story. Automatically checks the deploy version first if fingerprinting is installed.

### 8. Critique flows for simplicity and redundancy

```
/ux-flow
```

Asks "how could this be simpler, how could this be clearer?" for each core journey — friction scorecards against the catalog's ideal paths, cross-journey redundancy hunting (duplicate paths, duplicate information, overlapping features), and a visual-hierarchy audit. Produces ranked simplification proposals and files them as `needs-design` issues. Reuses ux-walker screenshots when fresh.

### 8b. Improve one section end to end, with narrated videos

```
/ux-auto-improve              # pick the next unreviewed section
/ux-auto-improve Inbox        # or name one
```

One round: a cheap reviewer critiques the section, Opus or Fable judges the proposals for user experience and argues against them, cheap implementers build the survivors in parallel (each with a failing regression test first), and the lead tests and merges. Every merged improvement gets a short before/after walkthrough video narrated in a natural female voice, with on-screen rings and captions on whatever the narration is talking about. Changes that are only in code get large-type illustrations instead. Run it under `/loop` to keep going section by section.

Requirements: `ffmpeg`, `jq` and `bc`; Playwright for recording; `ELEVENLABS_API_KEY` for the voice (falls back to macOS `say` without it; `UX_VOICE_ID` picks another voice). Only the narration text is sent to ElevenLabs. Optional: [`agent-desktop`](https://github.com/vercel-labs/agent-desktop) to check desktop apps without taking over your screen.

### Walking a native macOS app instead

The same three steps, against a Mac app rather than a browser. One-time setup:

```bash
bash skills/ux-walker-native/driver/install.sh
```

This builds the `nativeui` driver into `~/.claude/bin` and reports whether it is
allowed to drive apps. If it says `accessibility_trusted: false`, enable your
terminal in **System Settings › Privacy & Security › Accessibility**, then fully
quit and relaunch that terminal — a new tab or window is not enough, because the
running process keeps the old permission state.

```
/ux-paths-native
/ux-walker-native MyApp
/ux-flow-native
```

`ux-walker-native` takes the app's name as it appears in the menu bar; run
`~/.claude/bin/nativeui apps` to list candidates. The driver on its own is a
usable tool:

```bash
nativeui snapshot --app MyApp          # every control: role, label, value, frame
nativeui click "Save" --app MyApp      # target by visible label
nativeui geometry --app MyApp          # uneven siblings, edge drift, overflow
nativeui screenshot shot.png --app MyApp
```

Two caveats worth knowing before you start. Walks run at most 3–4 stories in
parallel because an app has one keyboard and one cursor, unlike browser tabs.
And two web checks have no native equivalent: responsive breakpoints (replaced
with a narrow-window reflow check) and the network waterfall (replaced with the
app's own log output).

### 9. Research before adopting

```
/research-spike "Should we use Prisma or Drizzle for the ORM?"
```

### 10. Debug a bug

```
/debug
```

7-phase deterministic workflow: symptom → archaeology → reproduce → logs → hypothesis → fix → regression test.

### 11. Mine session transcripts for learnings

```
/mine-transcripts
```

Discovers sub-agent JSONLs, mines them in parallel for dead ends, silently-recovered errors, and design sub-decisions, then promotes high-confidence findings to durable docs.

### 12. Guard against regressions

```
/regression-guard
```

Generates unit and regression tests for the last fix.

---

## Autonomous Backlog Implementation (issue-groomer + issue-implementer)

Two autonomous agents form a continuous pipeline from raw idea to merged, tested PR — with no human involvement between invocation and completion.

### Pipeline: Groomer → Implementer

```
open (no status)
  → [issue-groomer]     status:grooming
  → [issue-groomer]     status:ready         ← HANDOFF LABEL
                     OR status:blocked        (exhaustively groomed, path-decision needed)
                     OR status:grooming removed + unassigned  (failed — operational, auto-retried next run)

status:ready
  → [issue-implementer] status:in-progress
  → PR (Closes #N)      → merged
```

`status:ready` is the handoff label between the two agents. The groomer writes it; the implementer reads it.

| Agent | Trigger | Output |
|-------|---------|--------|
| `issue-groomer` | Open issues with no `status:*` label | `status:ready` (claimable), `status:blocked` (groomed, decision pending), or `groom_status:failed` (operational error, auto-retried) |
| `issue-implementer` | Issues labeled `status:ready` | Tested PR with red → green → regression audit trail; issue closed on merge |

**Blocked path:** `status:blocked` means the issue is fully groomed — not half-done. A genuine product/path decision needs a human (or review agent) before implementation can proceed. Once resolved, the issue transitions back to `status:ready` and the implementer picks it up.

**Failed path:** `groom_status:failed` is an OPERATIONAL outcome — a tool error, network failure, or retry-budget exhaustion. It is NOT a product decision and requires NO human action. The groomer releases the claim (removes `status:grooming`, unassigns) and the issue returns to status-less for automatic retry on the next run. Distinguish from `blocked`: blocked = human decision needed; failed = operational, auto-retried.

### issue-groomer

Claims status-less issues one at a time → researches each deeply (codebase + product docs + external APIs) → fills the issue template exhaustively with behavior contract, verified file paths, assumptions, and alternatives → applies `status:ready` or `status:blocked` → loops until the backlog is groomed. Unattended after invocation.

```
--agent issue-groomer
```

For a cautious first run (one issue only):

```
--agent issue-groomer max_issues_per_run=1
```

**V1 constraint:** sequential and single-instance only. Never run two issue-groomer instances against the same repo simultaneously.

For the full runbook — preconditions, exact `gh label create` commands, stop conditions, WATCH mode, kill switch, and first-run guidance — see [`skills/coordinator/docs/issue-groomer-runbook.md`](skills/coordinator/docs/issue-groomer-runbook.md).

### issue-implementer

Claims the oldest `status:ready` issue → grounds itself against the codebase → delegates a TDD worker (red → green → regression commits) → runs review and test passes → opens a PR whose body contains the full DoD checklist, audit-trail commit links, and a collapsible machine-readable report → closes the issue → loops to the next ready issue. Stops when the backlog is clear, `max_issues_per_run` is reached, or a stop condition trips.

```
--agent issue-implementer
```

For a cautious first run (one issue only):

```
--agent issue-implementer max_issues_per_run=1
```

**V1 constraint:** sequential and single-instance only. Never run two issue-implementer instances against the same repo simultaneously.

For the full runbook — preconditions, label setup with exact `gh label create` commands, stop conditions, kill switch, and first-run guidance — see [`skills/coordinator/docs/issue-implementer-runbook.md`](skills/coordinator/docs/issue-implementer-runbook.md).

---

## Workflow Scripts

The `workflows/` directory contains deterministic multi-agent orchestration scripts that leverage Claude Code's Workflow runtime. These provide typed outputs, parallel execution, and adversarial verification — capabilities beyond what prompt-based skills can achieve.

| Workflow | Agents | Pattern | Description |
|----------|--------|---------|-------------|
| **mine-transcripts.js** | 5-8 | Discover → parallel pipeline → consolidate | Sweeps sub-agent JSONLs with typed schemas, dedupes across slices, persists to learning docs |
| **code-review.js** | 11-16 | 5 parallel reviewers → adversarial verify per finding | Reviews across correctness, security, performance, concurrency, and API contracts. Skeptics refute false positives before reporting. |
| **ux-walker.js** | 3-20+ | Preflight → parallel walks → triage → report | Deploy verification, parallel story walking, structured findings with severity classification |

### Using Workflows

Workflows run when you ask Claude Code to "use a workflow" or include "ultracode" in your prompt:

```
use a workflow for mine-transcripts
```

Or copy to your project's `.claude/workflows/` for direct `/command` invocation:

```bash
cp workflows/mine-transcripts.js .claude/workflows/
# Now available as /mine-transcripts in Claude Code
```

### Key Advantages Over Prompt-Based Skills

- **Typed outputs**: JSON Schema contracts on every agent call — no parsing, automatic retry on mismatch
- **Parallel execution**: `pipeline()` streams items through stages without barriers; `parallel()` for fan-out
- **Adversarial verification**: Independent skeptics refute findings before they're reported
- **Deterministic control flow**: Loops, conditionals, and error handling in JavaScript, not natural language
- **Resumable**: Completed agents return cached results if the script is re-run

---

## Codex CLI Coordinator

The coordinator pattern works with Codex CLI via its MCP server mode. Codex supports:

- **Hooks**: Same lifecycle events as Claude Code (SessionStart, PreToolUse, PostToolUse, Stop)
- **Skills**: First-class `SKILL.md` support with progressive disclosure
- **AGENTS.md**: Hierarchical instructions (equivalent to CLAUDE.md)
- **Subagents**: Native spawning with `max_threads` and `max_depth` config
- **MCP Server**: `codex mcp-server` exposes `codex` and `codex-reply` tools for external orchestration

See `codex/` directory for Codex-specific configuration files.

### Known Codex Limitations

- `type: "agent"` hook handlers are parsed but not yet functional
- `async: true` on hooks is parsed but skipped
- Automatic delegation (`delegation_mode = "skill_auto"`) is not yet implemented (tracked in openai/codex#18193)
- Project-local hook discovery may require global config in some versions

---

## GitHub Issue Templates

The `setup-repo` skill installs three structured issue templates:

### Feature Slice
Behavior contracts, design specs, TDD audit trail, agent todo checklist, regression risks, deploy impact, documentation handoff.

### Bug Regression
Reproduction steps, regression test plan (smallest test + behavior proof), blast radius, TDD audit trail.

### Research Spike
Question, options to compare, Context7 documentation sources, agent todo checklist, expected output.

---

## Development Process

The skill pack enforces a behavior-first TDD workflow:

1. **RED** — Write a failing test that defines the desired behavior
2. **GREEN** — Write the minimum code to make the test pass
3. **REFACTOR** — Clean up while keeping tests green

Every feature/bugfix produces three auditable commits:
```
test(red): TASK-042 failing tests for rate-limit
feat: TASK-042 implement per-IP rate limiting
test(regression): TASK-042 regression coverage
```

See `docs/process/` for the full workflow documentation.

---

## Directory Structure

```
developer-skill-pack/
├── .claude-plugin/
│   ├── plugin.json                    # Plugin manifest
│   └── marketplace.json               # Marketplace entry (enables /plugin marketplace add)
├── agents/                            # Symlinks -> skills/coordinator/agents/ (plugin agent exposure)
├── skills/
│   ├── ux-paths/                      # User journey story generator
│   │   ├── SKILL.md
│   │   └── references/
│   ├── ux-walker/                     # Browser-based UX testing
│   │   ├── SKILL.md
│   │   ├── references/                # Rubrics + visual-inspection protocol + geometry-audit.js
│   │   └── templates/
│   ├── ux-flow/                       # Simplicity & redundancy critique
│   │   ├── SKILL.md
│   │   └── references/                # Simplification heuristics
│   ├── ux-visual/                     # Visual & design-system critique + fixes
│   ├── ux-auto-improve/               # Review → judge → build → merge → narrated video loop
│   │   ├── SKILL.md
│   │   ├── references/                # Visual heuristics, solution rubric, layout-audit.js, second-opinion.mjs
│   │   └── templates/
│   ├── ux-paths-native/               # Native story generator (macOS/iOS)
│   │   └── SKILL.md
│   ├── ux-walker-native/              # Native UX testing via accessibility tree
│   │   ├── SKILL.md
│   │   ├── driver/                    # nativeui.swift + install.sh (the native agent-browser)
│   │   └── references/                # Action patterns + native inspection guide
│   ├── ux-flow-native/                # Native simplicity & redundancy critique
│   │   └── SKILL.md
│   ├── walk-the-issues/               # Issue grooming + implementation loop
│   │   ├── SKILL.md
│   │   └── references/
│   ├── coordinator/                   # Multi-agent orchestration
│   │   ├── SKILL.md
│   │   ├── agents/                    # 14 agent definitions
│   │   ├── schemas/                   # JSON Schema output contracts
│   │   └── templates/
│   ├── shipper/                       # Idea → researched, prototyped, build-ready spec
│   │   ├── SKILL.md
│   │   ├── references/                # Required contents of each spec file
│   │   └── scripts/                   # check_spec.py: story-to-build-step consistency check
│   ├── deploy-check/                   # Version fingerprinting for deploy verification
│   │   └── SKILL.md
│   ├── mine-transcripts/               # Session transcript mining
│   │   └── SKILL.md
│   ├── setup-repo/                    # Repo scaffolding
│   │   ├── SKILL.md
│   │   └── references/               # GitHub templates, hooks, PR template
│   ├── debug/                         # 7-phase debugging workflow
│   │   └── SKILL.md
│   ├── regression-guard/              # Post-fix test coverage
│   │   └── SKILL.md
│   ├── research-spike/               # Structured research
│   │   └── SKILL.md
│   └── free-web-search/               # Free web search over MCP
│       ├── SKILL.md
│       └── scripts/search.sh
├── workflows/                         # Deterministic multi-agent workflow scripts
│   ├── mine-transcripts.js            # Parallel transcript mining with dedupe
│   ├── code-review.js                 # 5-dimension review + adversarial verify
│   └── ux-walker.js                   # Parallel story walking with deploy check
├── hooks/                             # TDD enforcement hooks
│   ├── tdd-reminder.sh
│   └── session-start.sh
├── codex/                             # OpenAI Codex CLI configuration
│   ├── AGENTS.md
│   └── config.toml
├── docs/
│   └── process/                       # Development workflow documentation
│       ├── development-workflow.md
│       ├── github-build-process.md
│       ├── behavior-tdd.md
│       └── regression-discipline.md
├── skills.sh.json                     # skills.sh display configuration
├── README.md
└── LICENSE
```

---

## Sources

This skill pack combines and extends:

- **[ux-toolkit](https://github.com/dennisonbertram/ux-toolkit)** — UX story generation, browser testing, issue implementation
- **[claude-coordinator](https://github.com/dennisonbertram/claude-coordinator)** — Multi-agent orchestration with JSON Schema contracts
- **[partyline](https://github.com/dennisonbertram/partyline)** — GitHub templates, TDD hooks, development process, learning system
- **[synthetix](https://github.com/dennisonbertram/synthetix)** — Behavior-first TDD, issue templates with agent checklists
- **[agent-university](https://github.com/dennisonbertram/agent-university)** — Hook architecture research, fleet-bus substrate, Codex compatibility

---

## License

MIT — see [LICENSE](LICENSE).

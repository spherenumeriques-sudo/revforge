# revforge ⚒️

> A self-improving code generator with a built-in review loop.

**revforge** is an [OpenClaw](https://openclaw.ai) skill that generates high-quality, production-ready code using an iterative Generator → Critic loop — inspired by adversarial training.

Instead of generating code once and hoping for the best, revforge makes two AI agents work against each other until the code passes a quality threshold.

---

## How it works

```
Task → [Generator Agent] → code
              ↓
        [Critic Agent] → score (0–10) + detailed feedback
              ↓
        Score ≥ threshold? → ✅ Done
              ↓ NO
        Feedback → [Generator Agent] → improved code → repeat
```

Each iteration, the critic scores the code on:
- **Correctness** — does it do what was asked?
- **Edge cases** — null, undefined, boundary values handled?
- **Code quality** — clean, readable, idiomatic?
- **Security** — no obvious vulnerabilities?
- **Performance** — no bottlenecks?

Default threshold: **7/10** — configurable up to 10.

---

## Real-world example

We used revforge to generate a geolocation utility (Haversine distance + radius filter) for a Next.js marketplace:

| Iteration | Score | Issue |
|-----------|-------|-------|
| 1 | 6/10 ❌ | Syntax bug, missing NaN guard, no input validation |
| 2 | **9/10 ✅** | All issues fixed, JSDoc added, proper error handling |

Final code was production-deployed with zero manual edits.

---

## Installation

```bash
# Install the .skill file in your OpenClaw workspace
cp revforge.skill ~/.openclaw/workspace/skills/
```

Or clone this repo into your skills directory:

```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/spherenumeriques-sudo/revforge
```

---

## Usage

Once installed, revforge activates automatically on complex coding tasks. Trigger it explicitly with:

> *"Use revforge to generate a function that..."*

Or configure in your agent prompt:

```
For any non-trivial coding task, use the revforge skill with threshold=7.
```

---

## Configuration

| Parameter | Default | Description |
|-----------|---------|-------------|
| `threshold` | 7 | Minimum score to accept (0–10) |
| `max_iter` | 5 | Max Generator→Critic rounds |
| `lang` | auto | Target language |

**Threshold guide:**
- Utility scripts → 6
- Feature code → 7 *(default)*
- Auth / payments → 9
- DB migrations → 9

---

## Files

```
revforge/
├── SKILL.md                    ← OpenClaw skill definition
├── scripts/
│   └── gan_loop.py             ← Prompt templates + orchestration logic
└── references/
    └── prompt-tuning.md        ← Advanced prompt customization guide
```

---

## Why "revforge"?

**rev** (review) + **forge** (to craft under pressure). Code forged through criticism.

---

## License

MIT — use freely, improve openly.

---

*Built with [OpenClaw](https://openclaw.ai)*

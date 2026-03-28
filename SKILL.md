---
name: revforge
description: "GAN-inspired multi-agent code generation with iterative quality improvement. Implements a Generator-Critic loop where a generator agent writes code and a critic agent reviews it with a score and detailed feedback. Iterates until quality threshold is met or max iterations reached. Use when generating non-trivial code that must be correct and production-ready, implementing features for a codebase, or when you want high-confidence code output. Triggers on: 'generate code with review', 'revforge', 'use the GAN coder', 'code with quality loop', 'generate and review', or any complex coding task where quality matters."
---

# GAN Coder — Generator-Critic Loop

Applies the GAN (Generative Adversarial Network) principle to code generation:
two specialized agents compete/collaborate until the code reaches a quality threshold.

## Workflow

```
Task → [Generator] → code
           ↓
       [Critic] → score (0-10) + feedback
           ↓
      score ≥ threshold? → YES → return code + report
           ↓ NO (max 5 iterations)
      feedback → [Generator] → improved code → loop
```

## Parameters (defaults)

| Param | Default | Description |
|-------|---------|-------------|
| `threshold` | 7 | Min score to accept code (0-10) |
| `max_iter` | 5 | Max generator-critic rounds |
| `lang` | auto-detect | Target language |

## Execution Steps

### 1. Parse the task

Extract from user request:
- What the code must do (functional spec)
- Language / framework context
- Files to read for context (if any)
- Quality threshold override (optional)

### 2. Run the loop via subagents

Use `sessions_spawn` to orchestrate. See `scripts/gan_loop.py` for the full orchestration script, or follow the manual loop below.

**Generator prompt template** (pass as task to subagent):
```
You are an expert [LANG] developer. Your only job is to write correct, clean, production-ready code.

Task: [TASK]
Context: [CONTEXT]
Previous critic feedback (iteration [N]): [FEEDBACK or "None — first attempt"]

Output ONLY the code block with no explanation. Use markdown fences.
```

**Critic prompt template** (pass as task to subagent):
```
You are a strict senior code reviewer. Review the following code for this task:

Task: [TASK]
Code:
[CODE]

Evaluate on:
1. Correctness — does it do what was asked?
2. Edge cases — are they handled?
3. Code quality — clean, readable, idiomatic?
4. Security — any obvious vulnerabilities?
5. Performance — any obvious bottlenecks?

Respond in this exact format:
SCORE: X/10
PASS: YES or NO (YES if score >= [THRESHOLD])
FEEDBACK:
- [point 1]
- [point 2]
...
VERDICT: [one sentence summary]
```

### 3. Loop control

- Parse critic output for `SCORE:` and `PASS:`
- If `PASS: YES` → exit loop, return code
- If `PASS: NO` and iterations < max → feed `FEEDBACK` back to generator
- If max iterations reached → return best code seen (highest score) with warning

### 4. Output

Present the final result as:
```
✅ GAN Coder — [N] iteration(s), score [X]/10

[final code block]

📋 Review log:
- Iteration 1: [score] — [verdict]
- Iteration 2: [score] — [verdict]
...
```

## Tips

- For simple tasks (score likely ≥ 8 on first try), use threshold=6 to avoid wasted iterations
- For security-sensitive code, raise threshold to 9
- Always pass relevant file context to the generator (paste key types, schemas, API shapes)
- The critic is intentionally strict — a 7/10 is good code
- See `references/prompt-tuning.md` for advanced prompt customization

## When to use subagents vs inline

- **Subagents** (`sessions_spawn`): best for long/complex tasks — each agent gets fresh context
- **Inline** (direct prompts): faster for small tasks — use when context is already loaded

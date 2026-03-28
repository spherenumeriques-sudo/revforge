#!/usr/bin/env python3
"""
GAN Coder — Orchestration script
Runs a Generator-Critic loop via OpenClaw subagents (sessions_spawn).

Usage (via OpenClaw agent):
  Read this script and follow its logic using sessions_spawn tool calls.
  
Direct CLI usage (optional):
  python3 gan_loop.py --task "Write a function that..." --threshold 7 --max-iter 5
"""

import argparse
import json
import re
import sys

GENERATOR_PROMPT = """You are an expert {lang} developer. Your only job is to write correct, clean, production-ready code.

Task: {task}

Context:
{context}

Previous critic feedback (iteration {iteration}):
{feedback}

Output ONLY the code block with no preamble or explanation. Use markdown fences (```{lang}...```)."""

CRITIC_PROMPT = """You are a strict senior code reviewer. Evaluate the following code rigorously.

Task the code must accomplish:
{task}

Code to review:
{code}

Rate on these criteria (each 0-2 points):
1. Correctness — does it correctly accomplish the task?
2. Edge cases — null/undefined/empty/boundary cases handled?
3. Code quality — clean, readable, idiomatic, well-named?
4. Security — no obvious vulnerabilities (injection, auth bypass, etc.)?
5. Performance — no obvious bottlenecks or unnecessary complexity?

Respond in this EXACT format (no deviations):
SCORE: X/10
PASS: YES or NO
FEEDBACK:
- [specific issue or praise, one per line]
VERDICT: [one sentence summary of the code quality]"""


def extract_score(critic_output: str) -> int:
    """Extract numeric score from critic response."""
    match = re.search(r'SCORE:\s*(\d+)/10', critic_output)
    return int(match.group(1)) if match else 0


def extract_pass(critic_output: str) -> bool:
    """Extract PASS/FAIL from critic response."""
    match = re.search(r'PASS:\s*(YES|NO)', critic_output, re.IGNORECASE)
    return match.group(1).upper() == 'YES' if match else False


def extract_feedback(critic_output: str) -> str:
    """Extract feedback section from critic response."""
    match = re.search(r'FEEDBACK:\n(.*?)(?:VERDICT:|$)', critic_output, re.DOTALL)
    return match.group(1).strip() if match else critic_output


def extract_code(generator_output: str) -> str:
    """Extract code from markdown fences."""
    match = re.search(r'```[\w]*\n(.*?)```', generator_output, re.DOTALL)
    return match.group(1).strip() if match else generator_output.strip()


def build_report(iterations: list) -> str:
    """Build a human-readable review log."""
    lines = []
    for i, it in enumerate(iterations, 1):
        lines.append(f"  Iteration {i}: {it['score']}/10 — {it['verdict']}")
    return "\n".join(lines)


# ─────────────────────────────────────────────
# Agent orchestration instructions (for AI use)
# ─────────────────────────────────────────────
ORCHESTRATION_INSTRUCTIONS = """
## How to use this script as an AI agent (via sessions_spawn)

For each iteration:

1. SPAWN GENERATOR:
   sessions_spawn(
     task=GENERATOR_PROMPT.format(
       lang=lang, task=task, context=context,
       iteration=i, feedback=feedback_so_far
     ),
     runtime="subagent",
     mode="run"
   )
   → Receive: code block

2. SPAWN CRITIC:
   sessions_spawn(
     task=CRITIC_PROMPT.format(task=task, code=code),
     runtime="subagent",
     mode="run"
   )
   → Receive: SCORE, PASS, FEEDBACK, VERDICT

3. CHECK: if PASS=YES or iteration >= max_iter → stop
   Otherwise: set feedback = FEEDBACK, increment iteration, goto 1

4. RETURN: final code + review log
"""

if __name__ == "__main__":
    print(ORCHESTRATION_INSTRUCTIONS)
    print("\nPrompt templates available as: GENERATOR_PROMPT, CRITIC_PROMPT")
    print("Helper functions: extract_score, extract_pass, extract_feedback, extract_code, build_report")

"""The seam between "which model wrote this" and everything downstream.

A provider does exactly one thing: text (and maybe images) in, raw response text out. It does
not parse, validate or write files — the pipeline does that identically for both providers, so
nothing after this point can tell which model ran.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol


@dataclass
class Turn:
    """One request/response pair, kept so the whole exchange can be logged.

    `usd` and `billed` are deliberately separate. The Claude CLI reports what a call would
    have cost through the API, but on a subscription nothing is actually charged for it; the
    Gemini free tier really is free, while still consuming a daily quota. Reporting either as
    money spent would be wrong, so the number and whether it was billed travel together.
    """
    prompt: str
    response: str
    provider: str
    model: str
    usd: float = 0.0             # what the call cost, or would have cost
    billed: bool = False         # True only when that usd is an actual charge
    tokens_in: int = 0
    tokens_out: int = 0


class CodegenProvider(Protocol):
    name: str
    model: str

    def generate(self, prompt: str, images: list[Path]) -> Turn:
        """First pass: produce beats.json + the composition."""
        ...

    def repair(self, prompt: str) -> Turn:
        """Fix pass. Text only — images are not re-sent."""
        ...


def extract_blocks(text: str, want_json: bool = True) -> tuple[str | None, str | None]:
    """Pull the fenced ```json and ```tsx blocks out of a response.

    Identical behaviour to tools/gemini_codegen_test.py:322, deliberately including
    `want_json=False` on the repair path. That flag is not a nicety: in the one repair turn on
    record the model returned an *unrequested* json block containing a completely different,
    hallucinated story. Parsing it would have silently destroyed a good beats.json.
    """
    tsx_m = re.search(r"```tsx\s*\n(.*?)```", text, re.DOTALL)
    tsx_code = tsx_m.group(1) if tsx_m else None
    beats_json = None
    if want_json:
        json_m = re.search(r"```json\s*\n(.*?)```", text, re.DOTALL)
        beats_json = json_m.group(1) if json_m else None
    return beats_json, tsx_code


def get_provider(name: str, model: str | None = None) -> CodegenProvider:
    if name == "gemini":
        from .gemini import GeminiProvider
        return GeminiProvider(model=model)
    if name == "claude":
        from .claude_cli import ClaudeCliProvider
        return ClaudeCliProvider(model=model)
    if name.startswith("claude:"):
        # "claude:sonnet" / "claude:opus" - the sub-model for the local CLI track.
        from .claude_cli import ClaudeCliProvider
        return ClaudeCliProvider(model=name.split(":", 1)[1] or None)
    raise ValueError(f"unknown model track {name!r} (expected 'gemini' or 'claude')")

"""Claude track — the local path, driven through the installed Claude Code CLI.

Why a subprocess rather than the API: the CLI runs against the subscription that is already
authenticated on this machine, so this track costs nothing per token. That was the whole point
of offering two model tracks.

Two mechanics worth knowing before editing this file:

  * The prompt goes in on **stdin**, never argv. The operating manual alone is ~40KB and
    Windows caps a command line at ~32KB, so passing it as an argument fails outright.
  * Images are handed over as **paths, not bytes**. Gemini has to have every PNG inlined into
    the request (~26MB for a nine-beat short); Claude Code just needs `--add-dir` plus the Read
    tool and it opens them itself.
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

from ..settings import claude_bin, tool_env
from .base import Turn

# Generous: a nine-beat short means reading ten images and writing ~120 lines of TSX.
TIMEOUT_SEC = 1800


class ClaudeCliProvider:
    name = "claude"

    def __init__(self, model: str | None = None):
        # None = whatever the CLI is configured to use. Only pass --model when asked, so the
        # user's own default is respected.
        self.model = model or "default"
        self._explicit_model = model

    def _run_json(self, prompt: str, add_dirs: list[Path]) -> dict:
        cmd = [claude_bin(), "-p", "--output-format", "json"]
        if self._explicit_model:
            cmd += ["--model", self._explicit_model]
        if add_dirs:
            # Read is enough — this provider generates text, it must not touch the repo.
            cmd += ["--allowedTools", "Read"]
            for d in add_dirs:
                cmd += ["--add-dir", str(d)]

        try:
            proc = subprocess.run(
                cmd, input=prompt, capture_output=True, text=True,
                encoding="utf-8", errors="replace", env=tool_env(), timeout=TIMEOUT_SEC,
            )
        except subprocess.TimeoutExpired as e:
            raise RuntimeError(
                f"the claude CLI did not finish within {TIMEOUT_SEC}s") from e

        if proc.returncode != 0:
            raise RuntimeError(
                f"claude CLI exited {proc.returncode}: "
                f"{(proc.stderr or proc.stdout or '').strip()[:2000]}")

        try:
            payload = json.loads(proc.stdout)
        except json.JSONDecodeError as e:
            raise RuntimeError(
                f"could not parse the claude CLI's JSON output: {e}\n"
                f"{proc.stdout[:2000]}") from e

        if payload.get("is_error"):
            raise RuntimeError(
                f"claude CLI reported an error "
                f"({payload.get('subtype')}): {payload.get('result')!r}")

        if not str(payload.get("result") or "").strip():
            raise RuntimeError("claude CLI returned an empty result")
        return payload

    def _turn(self, prompt: str, payload: dict) -> Turn:
        """Build a Turn, carrying the CLI's own cost and token accounting.

        `total_cost_usd` is what this call would have cost through the API. Running on a
        subscription, it is not an additional charge — hence billed=False.
        """
        usage = payload.get("usage") or {}
        return Turn(
            prompt=prompt, response=payload.get("result") or "",
            provider=self.name, model=self.model,
            usd=float(payload.get("total_cost_usd") or 0.0), billed=False,
            tokens_in=int(usage.get("input_tokens") or 0)
            + int(usage.get("cache_creation_input_tokens") or 0)
            + int(usage.get("cache_read_input_tokens") or 0),
            tokens_out=int(usage.get("output_tokens") or 0))

    def generate(self, prompt: str, images: list[Path]) -> Turn:
        dirs = sorted({img.parent for img in images})
        if images:
            listing = "\n".join(f"- {img}" for img in images)
            prompt = (
                f"{prompt}\n\n"
                f"## Reading the source images\n"
                f"The {len(images)} source images for this video are on disk at the absolute "
                f"paths below, listed in beat order. Use the Read tool to actually look at "
                f"them before deciding Ken Burns variants and pacing — do not infer their "
                f"content from the filenames.\n{listing}\n"
            )
        return self._turn(prompt, self._run_json(prompt, dirs))

    def repair(self, prompt: str) -> Turn:
        # Text-only, matching the Gemini repair path: the error and the broken file are all
        # that is needed, and re-sending images invites a rewrite instead of a fix.
        return self._turn(prompt, self._run_json(prompt, []))

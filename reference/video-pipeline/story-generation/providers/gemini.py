"""Gemini track — the free-API-key path that runs fully unattended.

This is the proven path (it produced shorts/short-7-kids-gemini), reused rather than
reimplemented. What it adds over tools/gemini_codegen_test.py is the two things a server needs
and a one-shot CLI does not: a timeout and a bounded retry. A ~26MB multimodal request against
a pro model is a multi-minute call, and the original script has no timeout at all — a hung
connection would wedge the job queue forever.
"""
from __future__ import annotations

import time
from pathlib import Path

from ..settings import GEMINI_PAID, require_key, text_price
from .base import Turn

# Free-tier eligible and confirmed working against a live key. Note that the *pro* models are
# listed by the models endpoint but grant `limit: 0` on the free tier — they appear available
# and then reject every request, so do not "upgrade" this default without testing it.
DEFAULT_MODEL = "gemini-3-flash-preview"
GENERATE_TEMPERATURE = 0.4
REPAIR_TEMPERATURE = 0.2  # lower — a repair should change as little as possible
MAX_ATTEMPTS = 3
BACKOFF_SEC = 5
# Milliseconds. A pro-model call with ~26MB of images inlined genuinely takes minutes, but
# without any ceiling a hung connection wedges the single worker forever.
TIMEOUT_MS = 900_000


class GeminiProvider:
    name = "gemini"

    def __init__(self, model: str | None = None):
        self.model = model or DEFAULT_MODEL
        self._client = None

    def _client_lazy(self):
        if self._client is None:
            from google import genai
            from google.genai import types
            self._client = genai.Client(
                api_key=require_key("GEMINI_API_KEY"),
                http_options=types.HttpOptions(timeout=TIMEOUT_MS))
        return self._client

    def _turn(self, prompt: str, resp) -> Turn:
        """Price the call from its tokens even when the free tier makes it $0.

        `usd` is what the call is worth at list price; `billed` says whether that is actually
        being charged. On the free tier nothing is, but the number is still the honest answer
        to "what happens when we move to a paid key" — and the tokens matter regardless,
        since they are what consumes the daily quota.
        """
        usage = getattr(resp, "usage_metadata", None)
        tin = int(getattr(usage, "prompt_token_count", 0) or 0)
        tout = int(getattr(usage, "candidates_token_count", 0) or 0)
        return Turn(
            prompt=prompt, response=resp.text or "", provider=self.name, model=self.model,
            usd=text_price(self.model, tin, tout), billed=GEMINI_PAID,
            tokens_in=tin, tokens_out=tout)

    def _call(self, contents: list, temperature: float):
        from google.genai import types

        cfg = types.GenerateContentConfig(temperature=temperature)
        last: Exception | None = None
        for attempt in range(1, MAX_ATTEMPTS + 1):
            try:
                resp = self._client_lazy().models.generate_content(
                    model=self.model, contents=contents, config=cfg)
                if not (resp.text or "").strip():
                    raise RuntimeError("empty response (safety block or refusal?)")
                return resp
            except Exception as e:  # noqa: BLE001 - the SDK raises a wide variety
                last = e
                message = str(e)
                # Never retry a client error. A retry re-uploads the entire request, and for a
                # nine-beat short that is ~26MB per attempt - three attempts against a quota
                # that cannot clear turns an instant rejection into a twenty-minute stall.
                if any(c in message for c in ("400", "401", "403", "404", "429")):
                    raise RuntimeError(self._explain(message)) from e
                if attempt < MAX_ATTEMPTS:
                    time.sleep(BACKOFF_SEC * attempt)
        raise RuntimeError(
            f"Gemini API failed after {MAX_ATTEMPTS} attempts: "
            f"{type(last).__name__}: {last}") from last

    def _explain(self, message: str) -> str:
        """Turn the SDK's wall of quota JSON into something actionable."""
        if "limit: 0" in message:
            return (f"the model {self.model!r} grants no free-tier quota at all - the API "
                    f"reports 'limit: 0', so every request is rejected. The models endpoint "
                    f"still lists it, which is why it looks available. Use a free-tier model "
                    f"such as {DEFAULT_MODEL!r} instead.")
        if "429" in message:
            return (f"Gemini rate-limited this key for {self.model!r}. Wait for the quota "
                    f"window to reset, or switch models.\n"
                    f"{message[:600]}")
        return (f"Gemini rejected the request for {self.model!r}:\n"
                f"{message[:1000]}")

    def generate(self, prompt: str, images: list[Path]) -> Turn:
        from google.genai import types

        contents: list = [prompt]
        for img in images:
            mime = "image/png" if img.suffix.lower() == ".png" else "image/jpeg"
            contents.append(types.Part.from_bytes(data=img.read_bytes(), mime_type=mime))
        return self._turn(prompt, self._call(contents, GENERATE_TEMPERATURE))

    def repair(self, prompt: str) -> Turn:
        return self._turn(prompt, self._call([prompt], REPAIR_TEMPERATURE))

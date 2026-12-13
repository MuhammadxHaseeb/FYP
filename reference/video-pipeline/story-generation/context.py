"""One job's identity and every path derived from it.

The repo derives three different names from one project (`short-7-kids-gemini` the slug,
`Short7KidsGemini` the composition id, `short-7-gemini` the shot folder) and they are *not*
computed from each other by hand anywhere — they were just typed consistently. Deriving them
in one place here is what makes a job reproducible from a slug alone.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from .settings import MEDIA_PROJECTS, REMOTION_OUT, SHORTS, SHOTS_SRC

SLUG_OK = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s or "short"


def comp_id_from_slug(slug: str) -> str:
    """`short-7-kids-gemini` -> `Short7KidsGemini`. PascalCase, no separators — the registry
    reads the id with a string regex and Remotion uses it as the output filename."""
    parts = [p for p in re.split(r"[^A-Za-z0-9]+", slug) if p]
    return "".join(p[:1].upper() + p[1:] for p in parts) or "Short"


@dataclass
class JobContext:
    slug: str
    style: str = "kenburns"          # kenburns | tsx
    model: str = "gemini"            # gemini | claude — writes the script AND the composition
    image_model: str = "gemini"      # a key in settings.IMAGE_MODELS, routed via OpenRouter
    claude_model: str = "sonnet"     # only used when model=="claude": sonnet | opus |
                                     # haiku, or a full model name. "" = CLI default
    art_style: str = "ghibli"        # a key in settings.STYLE_PRESETS, custom text,
                                     # or "auto" to let the script model choose
    title: str = ""
    brief: str = ""                  # free-form context from the user, before a script exists
    script_md: str = ""              # a finished beat sheet, when one is supplied directly
    comp_id: str = ""
    target_seconds: int = 40
    n_shots: int = 0                 # 0 = let the script model choose from the story
    voice: str = ""                  # ElevenLabs voice id; blank = the tool's default
    want_voice: bool = True
    want_sfx: bool = True
    want_music: bool = False
    log: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not SLUG_OK.match(self.slug):
            raise ValueError(
                f"slug {self.slug!r} must be lowercase kebab-case (letters, digits, hyphens)")
        if not self.comp_id:
            self.comp_id = comp_id_from_slug(self.slug)

    # --- project files (authored + generated inputs) ---
    @property
    def project_dir(self) -> Path:
        return SHORTS / self.slug

    @property
    def script_path(self) -> Path:
        return self.project_dir / "script.md"

    @property
    def beats_path(self) -> Path:
        return self.project_dir / "beats.json"

    @property
    def images_dir(self) -> Path:
        return self.project_dir / "images"

    @property
    def shotlist_path(self) -> Path:
        """The machine-readable script: beats, delivery tags and one image prompt each."""
        return self.project_dir / "shotlist.json"

    @property
    def char_ref_path(self) -> Path:
        """The character reference still, passed to every shot so faces do not drift.

        The `ref-` prefix matters: KenBurnsRecipe.images_for_prompt() filters it out, so this
        never gets mistaken for a beat.
        """
        return self.images_dir / "ref-character.png"

    @property
    def usage_path(self) -> Path:
        """Append-only record of every paid or metered call this project has made.

        On disk rather than in memory because a job spans two phases separated by the
        approval gate, and the totals have to survive that.
        """
        return self.project_dir / "usage.json"

    @property
    def sfx_plan_path(self) -> Path:
        return self.project_dir / "sfx-plan.json"

    @property
    def voice_dir(self) -> Path:
        return self.project_dir / "voice"

    @property
    def output_dir(self) -> Path:
        return self.project_dir / "output"

    @property
    def codegen_log(self) -> Path:
        return self.project_dir / "codegen-log.md"

    # --- Remotion side ---
    @property
    def shot_dir(self) -> Path:
        return SHOTS_SRC / self.slug

    @property
    def tsx_path(self) -> Path:
        return self.shot_dir / f"{self.comp_id}.tsx"

    @property
    def vo_gen_path(self) -> Path:
        return self.shot_dir / "vo.gen.ts"

    @property
    def render_path(self) -> Path:
        """Where render-all.mjs writes — always out/<compositionConfig.id>.mp4."""
        return REMOTION_OUT / f"{self.comp_id}.mp4"

    @property
    def media_dir(self) -> Path:
        """Remotion's public root is media/, so this is what staticFile('projects/<slug>/…')
        resolves against."""
        return MEDIA_PROJECTS / self.slug

    # --- deliverables ---
    @property
    def voiced_path(self) -> Path:
        return self.output_dir / f"{self.slug}-voiced.mp4"

    @property
    def sfx_path(self) -> Path:
        return self.output_dir / f"{self.slug}-sfx.mp4"

    @property
    def final_path(self) -> Path:
        """The newest deliverable that actually exists, best first."""
        for p in (self.output_dir / f"{self.slug}-music.mp4", self.sfx_path,
                  self.voiced_path, self.render_path):
            if p.exists():
                return p
        return self.render_path

    def ensure_dirs(self) -> None:
        for d in (self.project_dir, self.shot_dir, self.media_dir, self.output_dir):
            d.mkdir(parents=True, exist_ok=True)

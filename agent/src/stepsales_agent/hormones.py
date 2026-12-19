"""Hormon-Modul des Agenten — Kompatibilitäts-Schicht über das Paket ``voice-hormones``.

Die gesamte Logik (Engine, Profile, Prompt-Abschnitte, Tool) lebt im Paket
``voice-hormones`` (v0.3.1, aus StepSales v2 ausgelagert, #360). Dieses Modul hält die
öffentlichen Namen stabil, die Aufrufer und Tests verwenden, und bindet sie an das
eingebaute Profil ``stepsales_de``. Verhalten ist identisch zum früheren inline-Modul
(Test ``test_same_results_as_stepsales_v2`` im Paket).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from voice_hormones import prompt as _prompt
from voice_hormones.controller import HormoneController as _Controller
from voice_hormones.engine import Step
from voice_hormones.engine import advance as _advance
from voice_hormones.profile import HormoneProfile

# Profil dieses Agenten. Ein anderes Profil: ``HormoneProfile.builtin("<name>")``.
_PROFILE = HormoneProfile.builtin("stepsales_de")

# --- Konstanten (aus dem Profil abgeleitet) -------------------------------------------
BASELINE: dict[str, float] = dict(_PROFILE.baseline)
DIRECTIVES: dict[str, str] = dict(_PROFILE.directives)
HINT_PREFIX: str = _PROFILE.hint_prefix
MAX_HINTS: int = _PROFILE.max_hints
MEANING: dict[str, str] = dict(_PROFILE.meaning)
PROFILES: tuple[str, ...] = tuple(_PROFILE.directives)
SITUATIONS: tuple[str, ...] = tuple(_PROFILE.situations)
INTENSITIES: tuple[str, ...] = tuple(_PROFILE.intensities)


@dataclass
class HormoneState:
    """Zustand eines Gesprächs (gleiche Felder wie das Paket, mit Standardwerten)."""

    levels: dict[str, float] = field(default_factory=lambda: dict(BASELINE))
    profile: str = _PROFILE.start_profile
    hints_sent: int = 0
    # erreichte Profile in Reihenfolge, ohne Wiederholung (für Session-Tags)
    reached: list[str] = field(default_factory=list)
    # Hinweis eines endgültigen Profils, der noch nicht angekommen ist
    pending_hint: str | None = None

    @property
    def terminal(self) -> bool:
        return self.profile in _PROFILE.terminal


def advance(state: HormoneState, situation: str, intensity: str) -> Step:
    """Reine Rechnung im Profil ``stepsales_de``. Ändert ``state``."""
    return _advance(_PROFILE, state, situation, intensity)


def profile_for(levels: dict[str, float]) -> str:
    """Profil zu einer Werte-Lage (Profil ``stepsales_de``)."""
    return _PROFILE.profile_for(levels)


class HormoneController(_Controller):
    """Verbindet Tool, Zustand und Sprecherin — ein Controller je Gespräch."""

    def __init__(self, adapter: Any = None) -> None:
        super().__init__(_PROFILE, adapter)


VOICE_SECTION = "\n" + _PROFILE.voice_section


def backend_section() -> str:
    """Abschnitt für das Backend-Modell (GPT-Live)."""
    return _prompt.backend_section(_PROFILE)


def guide_tables() -> str:
    """Tabellen für ``docs/technik/08-hormone.md`` (Test prüft, dass die Doku sie enthält)."""
    return _prompt.guide_tables(_PROFILE)


__all__ = [
    "BASELINE",
    "DIRECTIVES",
    "HINT_PREFIX",
    "INTENSITIES",
    "MAX_HINTS",
    "MEANING",
    "PROFILES",
    "SITUATIONS",
    "Step",
    "VOICE_SECTION",
    "HormoneController",
    "HormoneState",
    "advance",
    "backend_section",
    "guide_tables",
    "profile_for",
]

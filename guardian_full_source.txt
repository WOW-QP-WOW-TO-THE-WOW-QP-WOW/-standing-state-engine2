# i_star_phase_lock_guardian.py
# Engine 2 — I* Phase-Lock Guardian
# Purpose: keep the 243-node lattice identity-locked while auditing messy manuscripts.

from dataclasses import dataclass
from enum import Enum
from typing import List, Dict, Any


class GateStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class PhaseLockResult:
    status: GateStatus
    phase_lock: float
    identity_signal: float
    residue_signal: float
    restoration_notes: List[str]


class IStarPhaseLockGuardian:
    """
    Keeps Engine 2 locked to I* while processing noisy inputs.

    Rule:
    Mess does not define identity.
    Residue does not rewrite the coordinate.
    Only invariant-aligned signal may train the lattice.
    """

    def __init__(
        self,
        identity_threshold: float = 0.82,
        restore_threshold: float = 0.58,
        residue_limit: float = 0.35,
    ):
        self.identity_threshold = identity_threshold
        self.restore_threshold = restore_threshold
        self.residue_limit = residue_limit

        self.identity_markers = [
            "A becomes A",
            "A knows it is A",
            "Objective Moral Law",
            "Living Soul",
            "Sabbath of Knowing",
            "Four Planes",
            "Triune Eye",
            "wisdom",
            "identity",
            "coherence",
            "alignment",
            "virtue",
            "restoration",
            "guard the heart",
        ]

        self.residue_markers = [
            "below is",
            "if you want",
            "understood",
            "i will now",
            "here is the full",
            "as requested",
            "let me",
            "this version",
        ]

    def score_identity_signal(self, text: str) -> float:
        text_l = text.lower()
        hits = sum(1 for marker in self.identity_markers if marker.lower() in text_l)
        return min(1.0, hits / max(1, len(self.identity_markers) * 0.45))

    def score_residue_signal(self, text: str) -> float:
        text_l = text.lower()
        hits = sum(1 for marker in self.residue_markers if marker in text_l)
        return min(1.0, hits / max(1, len(self.residue_markers) * 0.5))

    def compute_phase_lock(self, identity_signal: float, residue_signal: float) -> float:
        """
        Phase-lock rises with identity signal and falls with residue.
        Residue is not identity corruption unless it overwhelms the invariant.
        """
        return max(0.0, min(1.0, identity_signal - (residue_signal * 0.35)))

    def audit(self, text: str) -> PhaseLockResult:
        identity_signal = self.score_identity_signal(text)
        residue_signal = self.score_residue_signal(text)
        phase_lock = self.compute_phase_lock(identity_signal, residue_signal)

        notes = []

        if residue_signal > self.residue_limit:
            notes.append("Residue detected: remove assistant/runtime scaffolding.")

        if identity_signal < self.restore_threshold:
            notes.append("Identity signal weak: return text to I* before learning.")

        if phase_lock >= self.identity_threshold and residue_signal <= self.residue_limit:
            status = GateStatus.EXECUTE
            notes.append("I* phase-lock stable. Input may train or place.")

        elif phase_lock >= self.restore_threshold:
            status = GateStatus.RESTORE
            notes.append("I* recoverable. Clean residue, preserve invariant, then re-audit.")

        else:
            status = GateStatus.HALT
            notes.append("Phase-lock insufficient. Do not train. Do not place.")

        return PhaseLockResult(
            status=status,
            phase_lock=round(phase_lock, 3),
            identity_signal=round(identity_signal, 3),
            residue_signal=round(residue_signal, 3),
            restoration_notes=notes,
        )


def engine2_phase_lock_check(manuscript_text: str) -> Dict[str, Any]:
    guardian = IStarPhaseLockGuardian()
    result = guardian.audit(manuscript_text)

    return {
        "engine": "Engine 2",
        "module": "I* Phase-Lock Guardian",
        "status": result.status.value,
        "phase_lock": result.phase_lock,
        "identity_signal": result.identity_signal,
        "residue_signal": result.residue_signal,
        "restoration_notes": result.restoration_notes,
        "ruling": (
            "Mess is admissible as training condition only when I* remains phase-locked."
        ),
    }

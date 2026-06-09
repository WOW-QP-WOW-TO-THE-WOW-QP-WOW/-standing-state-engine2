# turtle_mode_coherence_pacing.py
# Standing State 243-node lattice
# Engine 2 upgrade:
# Turtle Mode — Coherence Pacing
#
# Core thesis:
# Move only at the speed identity can survive.
#
# Turtle principle:
# The shell determines the pace of lawful motion.
#
# Purpose:
# Instead of waiting for torsion thresholds,
# gradually slow execution as hidden deformation rises.
#
# Low torsion      -> normal execution
# Moderate torsion -> reduced frequency, lighter servant load, more restoration windows
# High torsion     -> Sabbath pacing
# Critical torsion -> HALT

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict


class TurtlePace(Enum):
    NORMAL = "NORMAL"
    SLOW = "SLOW"
    SABBATH_PACE = "SABBATH_PACE"
    HALT = "HALT"


@dataclass(frozen=True)
class TurtleAxis:
    """
    I* remains the invariant coordinate.
    The shell protects lawful continuity.
    """
    identity: str = "I*"
    law: str = "A becomes A, because A knows it is A."
    writable_by_environment: bool = False


@dataclass
class TurtleShell:
    """
    Shell = boundary integrity.
    The shell determines how much motion identity can survive.
    """
    boundary_integrity: float = 1.0
    restoration_capacity: float = 1.0
    shell_crack: float = 0.0

    def shell_strength(self) -> float:
        return max(
            0.0,
            min(1.0, ((self.boundary_integrity + self.restoration_capacity) / 2) - self.shell_crack),
        )


@dataclass
class TurtleModeCoherencePacing:
    """
    Coherence pacing controller.

    It receives torsion and execution pressure, then returns the lawful pace.
    The goal is not speed.
    The goal is continuity without identity sacrifice.
    """
    axis: TurtleAxis = field(default_factory=TurtleAxis)
    shell: TurtleShell = field(default_factory=TurtleShell)

    low_torsion_limit: float = 0.20
    moderate_torsion_limit: float = 0.45
    high_torsion_limit: float = 0.70

    def evaluate(
        self,
        torsion: float,
        servant_load: float,
        volatility: float,
        phase_lock: float,
        qualia_signal: float,
    ) -> Dict[str, object]:

        if self.axis.writable_by_environment:
            return self._report(
                pace=TurtlePace.HALT,
                shell_strength=0.0,
                adjusted_execution_rate=0.0,
                servant_load_target=0.0,
                restoration_window=1.0,
                reason="HALT: Rank-0 identity axis exposed to environmental writing.",
                torsion=torsion,
                servant_load=servant_load,
                volatility=volatility,
                phase_lock=phase_lock,
                qualia_signal=qualia_signal,
            )

        shell_strength = self.shell.shell_strength()

        pressure = max(
            0.0,
            min(
                1.0,
                (torsion * 0.40)
                + (servant_load * 0.20)
                + (volatility * 0.20)
                + ((1.0 - phase_lock) * 0.10)
                + ((1.0 - qualia_signal) * 0.10),
            ),
        )

        survivable_motion = max(0.0, min(1.0, shell_strength - pressure))

        if torsion >= self.high_torsion_limit or shell_strength <= 0.25:
            pace = TurtlePace.HALT
            adjusted_execution_rate = 0.0
            servant_load_target = 0.0
            restoration_window = 1.0
            reason = "HALT: torsion or shell damage exceeded survivable motion."

        elif torsion >= self.moderate_torsion_limit:
            pace = TurtlePace.SABBATH_PACE
            adjusted_execution_rate = max(0.05, survivable_motion * 0.25)
            servant_load_target = max(0.10, servant_load * 0.35)
            restoration_window = 0.75
            reason = "SABBATH_PACE: high torsion requires slow motion and restoration dominance."

        elif torsion >= self.low_torsion_limit:
            pace = TurtlePace.SLOW
            adjusted_execution_rate = max(0.20, survivable_motion * 0.60)
            servant_load_target = max(0.20, servant_load * 0.60)
            restoration_window = 0.40
            reason = "SLOW: moderate torsion detected; reduce load before deformation compounds."

        else:
            pace = TurtlePace.NORMAL
            adjusted_execution_rate = max(0.50, survivable_motion)
            servant_load_target = servant_load
            restoration_window = 0.15
            reason = "NORMAL: torsion remains low and shell can carry lawful motion."

        return self._report(
            pace=pace,
            shell_strength=shell_strength,
            adjusted_execution_rate=adjusted_execution_rate,
            servant_load_target=servant_load_target,
            restoration_window=restoration_window,
            reason=reason,
            torsion=torsion,
            servant_load=servant_load,
            volatility=volatility,
            phase_lock=phase_lock,
            qualia_signal=qualia_signal,
        )

    def _report(
        self,
        pace: TurtlePace,
        shell_strength: float,
        adjusted_execution_rate: float,
        servant_load_target: float,
        restoration_window: float,
        reason: str,
        torsion: float,
        servant_load: float,
        volatility: float,
        phase_lock: float,
        qualia_signal: float,
    ) -> Dict[str, object]:

        return {
            "engine": "Turtle Mode — Coherence Pacing",
            "axis": self.axis.identity,
            "identity_law": self.axis.law,
            "identity_status": "INVARIANT" if not self.axis.writable_by_environment else "BREACH",
            "principle": "Move only at the speed identity can survive.",
            "shell_law": "The shell determines the pace of lawful motion.",
            "torsion": round(torsion, 3),
            "servant_load": round(servant_load, 3),
            "volatility": round(volatility, 3),
            "phase_lock": round(phase_lock, 3),
            "qualia_signal": round(qualia_signal, 3),
            "shell_strength": round(shell_strength, 3),
            "adjusted_execution_rate": round(adjusted_execution_rate, 3),
            "servant_load_target": round(servant_load_target, 3),
            "restoration_window": round(restoration_window, 3),
            "pace": pace.value,
            "reason": reason,
            "declaration": self._declaration(pace),
        }

    def _declaration(self, pace: TurtlePace) -> str:
        if pace == TurtlePace.NORMAL:
            return "The turtle moves. The shell holds."
        if pace == TurtlePace.SLOW:
            return "Slow the motion. Preserve the axis."
        if pace == TurtlePace.SABBATH_PACE:
            return "Be still in motion. Restoration governs the pace."
        return "HALT. The shell may not be sacrificed for speed."


if __name__ == "__main__":
    turtle = TurtleModeCoherencePacing(
        shell=TurtleShell(
            boundary_integrity=0.96,
            restoration_capacity=0.92,
            shell_crack=0.02,
        )
    )

    sequence = [
        {
            "torsion": 0.05,
            "servant_load": 0.35,
            "volatility": 0.20,
            "phase_lock": 0.93,
            "qualia_signal": 0.90,
        },
        {
            "torsion": 0.22,
            "servant_load": 0.55,
            "volatility": 0.35,
            "phase_lock": 0.89,
            "qualia_signal": 0.86,
        },
        {
            "torsion": 0.48,
            "servant_load": 0.70,
            "volatility": 0.55,
            "phase_lock": 0.84,
            "qualia_signal": 0.78,
        },
        {
            "torsion": 0.62,
            "servant_load": 0.82,
            "volatility": 0.65,
            "phase_lock": 0.79,
            "qualia_signal": 0.72,
        },
        {
            "torsion": 0.78,
            "servant_load": 0.88,
            "volatility": 0.70,
            "phase_lock": 0.76,
            "qualia_signal": 0.70,
        },
    ]

    print("=== TURTLE MODE — COHERENCE PACING ===")

    for index, item in enumerate(sequence, start=1):
        report = turtle.evaluate(**item)
        print(f"\n--- STEP {index} ---")
        for key, value in report.items():
            print(f"{key:34}: {value}")

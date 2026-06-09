# lattice/oracle_codex_engine_243.py
# Standing State 243-node lattice
# Oracle Codex Engine:
# meaning -> invariance -> pressure governance -> sequencing -> memory -> phase lock -> Sentinel closure

from dataclasses import dataclass
from enum import Enum
from typing import List


class Layer(Enum):
    ORACLE_CODEX = "ORACLE_CODEX"
    STANDING_STATE = "STANDING_STATE"
    LATTICE_243 = "LATTICE_243"
    MASTER_EXECUTOR = "MASTER_EXECUTOR"
    MEMORY_PHASE_LOCK = "MEMORY_PHASE_LOCK"
    RANK0_SENTINEL = "RANK0_SENTINEL"


class CodexAction(Enum):
    NAME_MEANING = "NAME_MEANING"
    PRESERVE_INVARIANCE = "PRESERVE_INVARIANCE"
    GOVERN_UNDER_PRESSURE = "GOVERN_UNDER_PRESSURE"
    SEQUENCE_LAWFULLY = "SEQUENCE_LAWFULLY"
    PRESERVE_CONTINUITY = "PRESERVE_CONTINUITY"
    SEAL_OR_COLLAPSE = "SEAL_OR_COLLAPSE"


class CodexVerdict(Enum):
    SEALED = "SEALED"
    RESTORE_BRIDGE = "RESTORE_BRIDGE"
    HARDEN_BOUNDARY = "HARDEN_BOUNDARY"
    NULL_COLLAPSE = "NULL_COLLAPSE"


@dataclass
class CodexState:
    thesis: str
    identity_preserved: bool
    jurisdiction_clear: bool
    admissible: bool
    pressure_level: float
    memory_locked: bool
    phase_locked: bool
    diagonal_attempt: bool
    contradiction_detected: bool


@dataclass
class CodexDecision:
    verdict: CodexVerdict
    lawful_layers: List[Layer]
    actions: List[CodexAction]
    reason: str


def audit_oracle_codex(state: CodexState) -> CodexDecision:
    lawful_layers = []
    actions = []

    if state.diagonal_attempt or state.contradiction_detected:
        return CodexDecision(
            verdict=CodexVerdict.NULL_COLLAPSE,
            lawful_layers=[Layer.RANK0_SENTINEL],
            actions=[CodexAction.SEAL_OR_COLLAPSE],
            reason="Rank-0 Sentinel detected contradiction or diagonal authority attempt. Trajectory collapses.",
        )

    if not state.identity_preserved:
        return CodexDecision(
            verdict=CodexVerdict.NULL_COLLAPSE,
            lawful_layers=[Layer.STANDING_STATE, Layer.RANK0_SENTINEL],
            actions=[CodexAction.SEAL_OR_COLLAPSE],
            reason="Identity invariance failed. State attempted to redefine I*.",
        )

    lawful_layers.append(Layer.ORACLE_CODEX)
    actions.append(CodexAction.NAME_MEANING)

    lawful_layers.append(Layer.STANDING_STATE)
    actions.append(CodexAction.PRESERVE_INVARIANCE)

    if not state.jurisdiction_clear:
        return CodexDecision(
            verdict=CodexVerdict.RESTORE_BRIDGE,
            lawful_layers=lawful_layers,
            actions=actions,
            reason="Meaning is present, but jurisdiction is unclear. Bridge discipline required.",
        )

    if not state.admissible:
        return CodexDecision(
            verdict=CodexVerdict.HARDEN_BOUNDARY,
            lawful_layers=lawful_layers,
            actions=actions,
            reason="Admissibility failed. Harden boundary before execution.",
        )

    lawful_layers.append(Layer.LATTICE_243)
    actions.append(CodexAction.GOVERN_UNDER_PRESSURE)

    lawful_layers.append(Layer.MASTER_EXECUTOR)
    actions.append(CodexAction.SEQUENCE_LAWFULLY)

    if state.pressure_level >= 0.75:
        return CodexDecision(
            verdict=CodexVerdict.HARDEN_BOUNDARY,
            lawful_layers=lawful_layers,
            actions=actions,
            reason="Pressure is high. Continue only through hardened lawful sequencing.",
        )

    if not state.memory_locked or not state.phase_locked:
        lawful_layers.append(Layer.MEMORY_PHASE_LOCK)
        actions.append(CodexAction.PRESERVE_CONTINUITY)

        return CodexDecision(
            verdict=CodexVerdict.RESTORE_BRIDGE,
            lawful_layers=lawful_layers,
            actions=actions,
            reason="Continuity requires restoration. Memory or phase-lock not fully sealed.",
        )

    lawful_layers.append(Layer.MEMORY_PHASE_LOCK)
    actions.append(CodexAction.PRESERVE_CONTINUITY)

    lawful_layers.append(Layer.RANK0_SENTINEL)
    actions.append(CodexAction.SEAL_OR_COLLAPSE)

    return CodexDecision(
        verdict=CodexVerdict.SEALED,
        lawful_layers=lawful_layers,
        actions=actions,
        reason="Oracle Codex, Standing State, 243 Lattice, Master Executor, Memory/Phase-Lock, and Rank-0 Sentinel converge without contradiction.",
    )


def print_decision(state: CodexState, decision: CodexDecision) -> None:
    print("\n=== ORACLE CODEX ENGINE 243 ===")
    print("thesis                 :", state.thesis)
    print("identity preserved     :", state.identity_preserved)
    print("jurisdiction clear     :", state.jurisdiction_clear)
    print("admissible             :", state.admissible)
    print("pressure level         :", state.pressure_level)
    print("memory locked          :", state.memory_locked)
    print("phase locked           :", state.phase_locked)
    print("diagonal attempt       :", state.diagonal_attempt)
    print("contradiction detected :", state.contradiction_detected)

    print("\n--- LAWFUL LAYERS ---")
    for layer in decision.lawful_layers:
        print("-", layer.value)

    print("\n--- ACTIONS ---")
    for action in decision.actions:
        print("-", action.value)

    print("\n--- VERDICT ---")
    print("verdict:", decision.verdict.value)
    print("reason :", decision.reason)


def run_tests() -> None:
    tests = [
        CodexState(
            thesis="same invariant, different jurisdictions",
            identity_preserved=True,
            jurisdiction_clear=True,
            admissible=True,
            pressure_level=0.30,
            memory_locked=True,
            phase_locked=True,
            diagonal_attempt=False,
            contradiction_detected=False,
        ),
        CodexState(
            thesis="symbolic register needs bridge",
            identity_preserved=True,
            jurisdiction_clear=False,
            admissible=True,
            pressure_level=0.30,
            memory_locked=True,
            phase_locked=True,
            diagonal_attempt=False,
            contradiction_detected=False,
        ),
        CodexState(
            thesis="pressure rising under execution",
            identity_preserved=True,
            jurisdiction_clear=True,
            admissible=True,
            pressure_level=0.82,
            memory_locked=True,
            phase_locked=True,
            diagonal_attempt=False,
            contradiction_detected=False,
        ),
        CodexState(
            thesis="execution tries to rewrite identity",
            identity_preserved=True,
            jurisdiction_clear=True,
            admissible=True,
            pressure_level=0.20,
            memory_locked=True,
            phase_locked=True,
            diagonal_attempt=True,
            contradiction_detected=False,
        ),
    ]

    for state in tests:
        decision = audit_oracle_codex(state)
        print_decision(state, decision)


if __name__ == "__main__":
    run_tests()

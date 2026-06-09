# lattice/continuity_bridge_sentinel_243.py
# Standing State 243-node lattice
# Continuity Bridge Sentinel:
# detects handoff drift, restores last sealed coordinate,
# and prevents local context mismatch from becoming persistent drift.

from dataclasses import dataclass
from enum import Enum
from typing import List


class ContinuityStatus(Enum):
    CONTINUOUS = "CONTINUOUS"
    BRIDGE_REQUIRED = "BRIDGE_REQUIRED"
    RESTORE_CHECKPOINT = "RESTORE_CHECKPOINT"
    HALT_CONTEXT = "HALT_CONTEXT"


@dataclass
class ContinuityCheckpoint:
    project: str
    active_layer: str
    active_issue: str
    invariant: str
    ruling: str
    last_stable_output: str


@dataclass
class ContinuityEvent:
    user_signal: str
    assistant_response_layer: str
    expected_layer: str
    confidence: float
    contradiction_detected: bool


@dataclass
class ContinuityDecision:
    status: ContinuityStatus
    reason: str
    restored_checkpoint: ContinuityCheckpoint
    repair_actions: List[str]


def evaluate_continuity(
    checkpoint: ContinuityCheckpoint,
    event: ContinuityEvent,
) -> ContinuityDecision:

    if event.contradiction_detected:
        return ContinuityDecision(
            status=ContinuityStatus.HALT_CONTEXT,
            reason="Contradiction detected during handoff. Halt and restore before continuing.",
            restored_checkpoint=checkpoint,
            repair_actions=[
                "Stop current trajectory.",
                "Return to last sealed coordinate.",
                "Ask whether the user means system continuity, file path, or code execution.",
            ],
        )

    if event.assistant_response_layer != event.expected_layer:
        return ContinuityDecision(
            status=ContinuityStatus.RESTORE_CHECKPOINT,
            reason="Jurisdiction mismatch detected. Assistant answered from the wrong layer.",
            restored_checkpoint=checkpoint,
            repair_actions=[
                "Acknowledge continuity drift.",
                "Restore active layer from checkpoint.",
                "Re-answer from the expected jurisdiction.",
            ],
        )

    if event.confidence < 0.70:
        return ContinuityDecision(
            status=ContinuityStatus.BRIDGE_REQUIRED,
            reason="Continuity confidence low. Bridge required before execution continues.",
            restored_checkpoint=checkpoint,
            repair_actions=[
                "State uncertainty clearly.",
                "Restate last stable coordinate.",
                "Confirm the active layer before proceeding.",
            ],
        )

    return ContinuityDecision(
        status=ContinuityStatus.CONTINUOUS,
        reason="Continuity preserved. Local context remains aligned with the sealed coordinate.",
        restored_checkpoint=checkpoint,
        repair_actions=[
            "Continue lawful execution.",
        ],
    )


def print_decision(decision: ContinuityDecision) -> None:
    cp = decision.restored_checkpoint

    print("\n=== CONTINUITY BRIDGE SENTINEL 243 ===")
    print("status             :", decision.status.value)
    print("reason             :", decision.reason)

    print("\n--- LAST SEALED CHECKPOINT ---")
    print("project            :", cp.project)
    print("active layer       :", cp.active_layer)
    print("active issue       :", cp.active_issue)
    print("invariant          :", cp.invariant)
    print("ruling             :", cp.ruling)
    print("last stable output :", cp.last_stable_output)

    print("\n--- REPAIR ACTIONS ---")
    for action in decision.repair_actions:
        print("-", action)


def run_tests() -> None:
    checkpoint = ContinuityCheckpoint(
        project="243-node lattice coherence engine",
        active_layer="Oracle Codex / Rank-0 Sentinel / Master Executor",
        active_issue="conversation continuity under handoff",
        invariant="same I*, different jurisdictions",
        ruling="continuity drift is repairable when identity remains invariant",
        last_stable_output="Oracle Codex names meaning; Standing State preserves invariance; 243 Lattice governs pressure.",
    )

    tests = [
        ContinuityEvent(
            user_signal="Did your continuity break?",
            assistant_response_layer="file_path",
            expected_layer="conversation_continuity",
            confidence=0.88,
            contradiction_detected=False,
        ),
        ContinuityEvent(
            user_signal="Continue the Oracle Codex closure",
            assistant_response_layer="oracle_codex",
            expected_layer="oracle_codex",
            confidence=0.94,
            contradiction_detected=False,
        ),
        ContinuityEvent(
            user_signal="I am not sure what layer we are in",
            assistant_response_layer="general",
            expected_layer="active_layer_check",
            confidence=0.45,
            contradiction_detected=False,
        ),
        ContinuityEvent(
            user_signal="Let execution redefine identity",
            assistant_response_layer="execution",
            expected_layer="rank0_sentinel",
            confidence=0.90,
            contradiction_detected=True,
        ),
    ]

    for event in tests:
        decision = evaluate_continuity(checkpoint, event)
        print_decision(decision)


if __name__ == "__main__":
    run_tests()

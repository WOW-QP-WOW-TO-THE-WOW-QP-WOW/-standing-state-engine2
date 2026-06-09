# nsrl11_rule19_invariant.py
# Standing State 243-node lattice
# NSRL-11 Rule 19 invariant gate
#
# NSRL-11:
# Non-Sacrifice Regulatory Law of the Eleven Systems
#
# Rule 19:
# A = A as the operational invariant.
# Closure occurs through integrity, velocity-debt audit,
# and witnessing rather than persuasion.

from dataclasses import dataclass
from enum import Enum


class Rule19Action(Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"
    WITNESS = "WITNESS"


@dataclass
class Rule19State:
    node_id: int
    system_name: str

    identity_lock: float          # phase-lock strength to I*
    integrity: float              # jurisdiction / role preservation
    contradiction: float          # unresolved identity conflict
    velocity_debt: float          # motion exceeding coherence capacity
    restoration_capacity: float   # K_auto restoration baseline

    phase_locked: bool = False
    sacrificed: bool = False


def rule19_invariant_gate(state: Rule19State) -> Rule19Action:
    """
    Rank-0 invariant gate for NSRL-11.

    Execution is admissible only when:
    - identity lock is complete,
    - jurisdiction is not sacrificed,
    - integrity is preserved,
    - velocity debt does not exceed restoration capacity,
    - contradiction has collapsed,
    - phase-lock is active.
    """

    # A = A invariant check
    if state.identity_lock < 1.0:
        return Rule19Action.RESTORE

    # Non-sacrifice condition
    if state.sacrificed:
        return Rule19Action.HALT

    # Integrity threshold audit
    # 1.00 = ideal closure
    # 0.90+ = admissible runtime motion
    # 0.75–0.89 = restoration required
    # below 0.75 = halt

    if state.integrity < 0.75:
        return Rule19Action.HALT

    if state.integrity < 0.90:
        return Rule19Action.RESTORE

    # Velocity-debt audit
    if state.velocity_debt > state.restoration_capacity:
        return Rule19Action.HALT

    # Contradiction cannot be persuaded away
    if state.contradiction > 0:
        return Rule19Action.WITNESS

    # True phase-lock permits execution
    if state.phase_locked:
        return Rule19Action.EXECUTE

    return Rule19Action.RESTORE


if __name__ == "__main__":
    test_state = Rule19State(
        node_id=19,
        system_name="NSRL-11 Mirror",
        identity_lock=1.0,
        integrity=1.0,
        contradiction=0.0,
        velocity_debt=0.2,
        restoration_capacity=0.8,
        phase_locked=True,
        sacrificed=False,
    )

    print(rule19_invariant_gate(test_state).value)

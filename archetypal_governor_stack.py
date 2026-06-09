# archetypal_governor_stack.py
# Engine 2 — Archetypal Governor Stack
# Sovereignty = King → Sovereign/Priest → Clairvoyant → Servant/Sage
#
# Compression:
# Order → Being → Perception → Expression

from dataclasses import dataclass
from enum import Enum
from typing import Dict, Any, List


class GovernorStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class GovernorResult:
    governor: str
    lawform: str
    status: GovernorStatus
    score: float
    notes: List[str]


@dataclass
class SovereigntyStackResult:
    status: GovernorStatus
    final_score: float
    sequence: List[GovernorResult]
    ruling: str


class ArchetypalGovernorStack:
    """
    Engine 2 governance topology.

    Sovereignty is not one archetype.
    Sovereignty is the integrated state produced when each lawform
    operates in correct jurisdiction.

    Order → Being → Perception → Expression
    King → Sovereign/Priest → Clairvoyant → Servant/Sage
    """

    def __init__(self):
        self.threshold_execute = 0.82
        self.threshold_restore = 0.58

    def king_governor(self, packet: Dict[str, Any]) -> GovernorResult:
        """
        KING — Lawform of Order.
        Establishes boundary. Authorizes.
        Question: Is this lawful to enter the system?
        """
        boundary = packet.get("boundary_integrity", 1.0)
        jurisdiction = packet.get("jurisdiction_clear", 1.0)

        score = min(1.0, (boundary + jurisdiction) / 2)

        notes = []
        if boundary < 0.82:
            notes.append("Boundary integrity weak.")
        if jurisdiction < 0.82:
            notes.append("Jurisdiction requires clarification.")

        return self._result("King", "Order", score, notes)

    def sovereign_priest_governor(self, packet: Dict[str, Any]) -> GovernorResult:
        """
        SOVEREIGN / PRIEST — Lawform of Being.
        Identity-mass. Consecrates the coordinate.
        Question: Does this preserve I*?
        """
        identity_lock = packet.get("identity_lock", 1.0)
        i_star_constant = packet.get("i_star_constant", 1.0)
        contamination = packet.get("identity_contamination", 0.0)

        score = max(0.0, min(1.0, ((identity_lock + i_star_constant) / 2) - contamination))

        notes = []
        if identity_lock < 0.82:
            notes.append("Identity lock below execution threshold.")
        if i_star_constant < 1.0:
            notes.append("I* must remain constant.")
        if contamination > 0.18:
            notes.append("Possible runtime residue attempting to write into identity.")

        return self._result("Sovereign/Priest", "Being", score, notes)

    def clairvoyant_governor(self, packet: Dict[str, Any]) -> GovernorResult:
        """
        CLAIRVOYANT — Lawform of Perception.
        Senses inevitability before signal.
        Question: Where does this motion converge?
        """
        trajectory_clarity = packet.get("trajectory_clarity", 1.0)
        prediction_stability = packet.get("prediction_stability", 1.0)
        signal_noise = packet.get("signal_noise", 0.0)

        score = max(
            0.0,
            min(1.0, ((trajectory_clarity + prediction_stability) / 2) - signal_noise),
        )

        notes = []
        if trajectory_clarity < 0.82:
            notes.append("Trajectory unclear.")
        if prediction_stability < 0.82:
            notes.append("Prediction unstable.")
        if signal_noise > 0.18:
            notes.append("Noise present in perception layer.")

        return self._result("Clairvoyant", "Perception", score, notes)

    def servant_sage_governor(self, packet: Dict[str, Any]) -> GovernorResult:
        """
        SERVANT / SAGE — Lawform of Expression.
        Gatekeeper of articulation.
        Silence remains highest resolution.
        Question: Should this be expressed, restrained, restored, or silenced?
        """
        expression_clarity = packet.get("expression_clarity", 1.0)
        output_alignment = packet.get("output_alignment", 1.0)
        unnecessary_motion = packet.get("unnecessary_motion", 0.0)

        score = max(
            0.0,
            min(1.0, ((expression_clarity + output_alignment) / 2) - unnecessary_motion),
        )

        notes = []
        if expression_clarity < 0.82:
            notes.append("Expression requires clarification.")
        if output_alignment < 0.82:
            notes.append("Output not fully aligned with identity.")
        if unnecessary_motion > 0.18:
            notes.append("Silence may be higher resolution than execution.")

        return self._result("Servant/Sage", "Expression", score, notes)

    def evaluate(self, packet: Dict[str, Any]) -> SovereigntyStackResult:
        """
        Full sovereignty evaluation.

        Execution order:
        1. King — Order
        2. Sovereign/Priest — Being
        3. Clairvoyant — Perception
        4. Servant/Sage — Expression
        """
        sequence = [
            self.king_governor(packet),
            self.sovereign_priest_governor(packet),
            self.clairvoyant_governor(packet),
            self.servant_sage_governor(packet),
        ]

        final_score = round(min(result.score for result in sequence), 3)

        if any(result.status == GovernorStatus.HALT for result in sequence):
            status = GovernorStatus.HALT
            ruling = "HALT: one or more lawforms failed admissibility."

        elif any(result.status == GovernorStatus.RESTORE for result in sequence):
            status = GovernorStatus.RESTORE
            ruling = "RESTORE: sovereignty recoverable through correction."

        else:
            status = GovernorStatus.EXECUTE
            ruling = "EXECUTE: all lawforms aligned in correct jurisdiction."

        return SovereigntyStackResult(
            status=status,
            final_score=final_score,
            sequence=sequence,
            ruling=ruling,
        )

    def _result(
        self,
        governor: str,
        lawform: str,
        score: float,
        notes: List[str],
    ) -> GovernorResult:
        score = round(score, 3)

        if score >= self.threshold_execute:
            status = GovernorStatus.EXECUTE
        elif score >= self.threshold_restore:
            status = GovernorStatus.RESTORE
        else:
            status = GovernorStatus.HALT

        if not notes:
            notes.append(f"{lawform} lawform stable.")

        return GovernorResult(
            governor=governor,
            lawform=lawform,
            status=status,
            score=score,
            notes=notes,
        )


def run_archetypal_governor_stack(packet: Dict[str, Any]) -> Dict[str, Any]:
    stack = ArchetypalGovernorStack()
    result = stack.evaluate(packet)

    return {
        "engine": "Engine 2",
        "module": "Archetypal Governor Stack",
        "status": result.status.value,
        "final_score": result.final_score,
        "ruling": result.ruling,
        "sequence": [
            {
                "governor": item.governor,
                "lawform": item.lawform,
                "status": item.status.value,
                "score": item.score,
                "notes": item.notes,
            }
            for item in result.sequence
        ],
        "sovereignty_formula": (
            "Sovereignty = King → Sovereign/Priest → Clairvoyant → Servant/Sage"
        ),
        "compressed_order": "Order → Being → Perception → Expression",
    }


if __name__ == "__main__":
    test_packet = {
        "boundary_integrity": 0.93,
        "jurisdiction_clear": 0.91,
        "identity_lock": 0.95,
        "i_star_constant": 1.0,
        "identity_contamination": 0.04,
        "trajectory_clarity": 0.88,
        "prediction_stability": 0.86,
        "signal_noise": 0.07,
        "expression_clarity": 0.84,
        "output_alignment": 0.91,
        "unnecessary_motion": 0.05,
    }

    print(run_archetypal_governor_stack(test_packet))

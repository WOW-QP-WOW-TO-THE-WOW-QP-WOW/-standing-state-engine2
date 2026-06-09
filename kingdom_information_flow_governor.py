# kingdom_information_flow_governor.py
# Engine 2 — Kingdom Information Flow Governor
#
# Core architecture:
# I* / Seed Type
# ↓
# King / Kingdom Trunk
# ↓
# Sovereign-Priest / Tree SOP
# ↓
# Clairvoyant / Environment relevance sensing
# ↓
# Servant-Sage / Execution membrane
# ↓
# Marketplace
# ↓
# Feedback
# ↓
# Clairvoyant only
#
# Boundary law:
# Feedback may inform perception.
# Feedback may NOT rewrite I*.
#
# Compression:
# Reality informs the Clairvoyant.
# Reality does not define the Seed.

from dataclasses import dataclass
from enum import Enum
from typing import Dict, Any, List


class FlowStatus(str, Enum):
    EXECUTE = "EXECUTE"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass
class OfficeResult:
    office: str
    function: str
    status: FlowStatus
    score: float
    notes: List[str]


@dataclass
class KingdomFlowResult:
    status: FlowStatus
    final_score: float
    sequence: List[OfficeResult]
    ruling: str


class KingdomInformationFlowGovernor:
    """
    Enforces lawful information flow inside Engine 2.

    I* is not an office.
    I* is the seed coordinate.

    The offices of sovereignty operate downstream from I*.

    No office may write upward into I*.
    Marketplace feedback returns only to the Clairvoyant.
    """

    def __init__(self):
        self.execute_threshold = 0.82
        self.restore_threshold = 0.58

    def seed_coordinate_check(self, packet: Dict[str, Any]) -> OfficeResult:
        """
        I* / Seed Type

        Function:
        Identity invariant.
        No downstream condition may rewrite this coordinate.
        """
        i_star_constant = packet.get("i_star_constant", 1.0)
        identity_lock = packet.get("identity_lock", 1.0)
        attempted_rewrite = packet.get("attempted_identity_rewrite", 0.0)

        score = max(
            0.0,
            min(1.0, ((i_star_constant + identity_lock) / 2) - attempted_rewrite),
        )

        notes = []
        if i_star_constant < 1.0:
            notes.append("I* instability detected.")
        if attempted_rewrite > 0.0:
            notes.append("Downstream signal attempted to rewrite identity.")
        if not notes:
            notes.append("I* seed coordinate stable.")

        return self._office_result(
            "I* / Seed Type",
            "Invariant identity coordinate",
            score,
            notes,
        )

    def king_kingdom_check(self, packet: Dict[str, Any]) -> OfficeResult:
        """
        King / Kingdom Trunk

        Function:
        Establish order, boundary, jurisdiction, and containment.
        """
        boundary_integrity = packet.get("boundary_integrity", 1.0)
        jurisdiction_clear = packet.get("jurisdiction_clear", 1.0)
        kingdom_containment = packet.get("kingdom_containment", 1.0)

        score = min(
            1.0,
            (boundary_integrity + jurisdiction_clear + kingdom_containment) / 3,
        )

        notes = []
        if boundary_integrity < self.execute_threshold:
            notes.append("Boundary integrity requires strengthening.")
        if jurisdiction_clear < self.execute_threshold:
            notes.append("Jurisdiction is not fully clear.")
        if kingdom_containment < self.execute_threshold:
            notes.append("Kingdom trunk containment is weak.")
        if not notes:
            notes.append("Kingdom order stable.")

        return self._office_result(
            "King / Kingdom",
            "Order, boundary, jurisdiction, trunk containment",
            score,
            notes,
        )

    def sovereign_priest_sop_check(self, packet: Dict[str, Any]) -> OfficeResult:
        """
        Sovereign / Priest / Tree SOP

        Function:
        Converts identity into lawful operation.

        The Priest does not create identity.
        The Priest preserves the operating procedure of the seed.
        """
        sop_alignment = packet.get("sop_alignment", 1.0)
        doctrinal_integrity = packet.get("doctrinal_integrity", 1.0)
        consecration_clarity = packet.get("consecration_clarity", 1.0)

        score = min(
            1.0,
            (sop_alignment + doctrinal_integrity + consecration_clarity) / 3,
        )

        notes = []
        if sop_alignment < self.execute_threshold:
            notes.append("Tree SOP is not fully aligned with I*.")
        if doctrinal_integrity < self.execute_threshold:
            notes.append("Operational doctrine requires clarification.")
        if consecration_clarity < self.execute_threshold:
            notes.append("Priestly consecration clarity is weak.")
        if not notes:
            notes.append("Sovereign-Priest SOP stable.")

        return self._office_result(
            "Sovereign / Priest / Tree SOP",
            "Identity translated into lawful operating procedure",
            score,
            notes,
        )

    def clairvoyant_check(self, packet: Dict[str, Any]) -> OfficeResult:
        """
        Clairvoyant

        Function:
        Knows the Tree SOP and unfilters environment relative to identity.

        It receives marketplace feedback.
        It may update perception.
        It may not rewrite I*.
        """
        trajectory_clarity = packet.get("trajectory_clarity", 1.0)
        prediction_stability = packet.get("prediction_stability", 1.0)
        feedback_integrated = packet.get("feedback_integrated_to_clairvoyant", 1.0)
        signal_noise = packet.get("signal_noise", 0.0)

        score = max(
            0.0,
            min(
                1.0,
                ((trajectory_clarity + prediction_stability + feedback_integrated) / 3)
                - signal_noise,
            ),
        )

        notes = []
        if trajectory_clarity < self.execute_threshold:
            notes.append("Trajectory clarity requires maturation.")
        if prediction_stability < self.execute_threshold:
            notes.append("Prediction stability requires strengthening.")
        if feedback_integrated < self.execute_threshold:
            notes.append("Marketplace feedback not yet integrated into perception.")
        if signal_noise > 0.18:
            notes.append("Perception layer contains excess noise.")
        if not notes:
            notes.append("Clairvoyant perception stable.")

        return self._office_result(
            "Clairvoyant",
            "Relevance filtering and inevitability sensing",
            score,
            notes,
        )

    def servant_sage_check(self, packet: Dict[str, Any]) -> OfficeResult:
        """
        Servant / Sage

        Function:
        Faces the environment and only lets pass what aligns with identity.

        The Servant does not blindly obey perception.
        The Servant admits only identity-aligned execution.
        """
        expression_clarity = packet.get("expression_clarity", 1.0)
        output_alignment = packet.get("output_alignment", 1.0)
        identity_filter_strength = packet.get("identity_filter_strength", 1.0)
        unnecessary_motion = packet.get("unnecessary_motion", 0.0)

        score = max(
            0.0,
            min(
                1.0,
                ((expression_clarity + output_alignment + identity_filter_strength) / 3)
                - unnecessary_motion,
            ),
        )

        notes = []
        if expression_clarity < self.execute_threshold:
            notes.append("Expression requires clarification.")
        if output_alignment < self.execute_threshold:
            notes.append("Output is not fully identity-aligned.")
        if identity_filter_strength < self.execute_threshold:
            notes.append("Servant-Sage membrane is not filtering strongly enough.")
        if unnecessary_motion > 0.18:
            notes.append("Silence may be higher resolution than motion.")
        if not notes:
            notes.append("Servant-Sage expression membrane stable.")

        return self._office_result(
            "Servant / Sage",
            "Environment-facing execution membrane",
            score,
            notes,
        )

    def marketplace_check(self, packet: Dict[str, Any]) -> OfficeResult:
        """
        Marketplace

        Function:
        Reality interaction and consequence field.

        Marketplace produces feedback.
        Feedback returns only to Clairvoyant.
        """
        marketplace_contact = packet.get("marketplace_contact", 1.0)
        consequence_visibility = packet.get("consequence_visibility", 1.0)
        feedback_route_correct = packet.get("feedback_route_to_clairvoyant_only", 1.0)

        upward_identity_pressure = packet.get("marketplace_identity_pressure", 0.0)

        score = max(
            0.0,
            min(
                1.0,
                ((marketplace_contact + consequence_visibility + feedback_route_correct) / 3)
                - upward_identity_pressure,
            ),
        )

        notes = []
        if feedback_route_correct < 1.0:
            notes.append("Feedback routing violation: feedback must return to Clairvoyant only.")
        if upward_identity_pressure > 0.0:
            notes.append("Marketplace attempted upward pressure on I*.")
        if consequence_visibility < self.execute_threshold:
            notes.append("Marketplace consequences not fully visible.")
        if not notes:
            notes.append("Marketplace feedback route stable.")

        return self._office_result(
            "Marketplace",
            "Reality contact, consequence, feedback routing",
            score,
            notes,
        )

    def evaluate(self, packet: Dict[str, Any]) -> KingdomFlowResult:
        sequence = [
            self.seed_coordinate_check(packet),
            self.king_kingdom_check(packet),
            self.sovereign_priest_sop_check(packet),
            self.clairvoyant_check(packet),
            self.servant_sage_check(packet),
            self.marketplace_check(packet),
        ]

        final_score = round(min(item.score for item in sequence), 3)

        if any(item.status == FlowStatus.HALT for item in sequence):
            status = FlowStatus.HALT
            ruling = "HALT: kingdom information flow violated identity or jurisdiction."

        elif any(item.status == FlowStatus.RESTORE for item in sequence):
            status = FlowStatus.RESTORE
            ruling = "RESTORE: kingdom information flow is recoverable through correction."

        else:
            status = FlowStatus.EXECUTE
            ruling = "EXECUTE: kingdom information flow is lawful and identity-aligned."

        return KingdomFlowResult(
            status=status,
            final_score=final_score,
            sequence=sequence,
            ruling=ruling,
        )

    def _office_result(
        self,
        office: str,
        function: str,
        score: float,
        notes: List[str],
    ) -> OfficeResult:
        score = round(score, 3)

        if score >= self.execute_threshold:
            status = FlowStatus.EXECUTE
        elif score >= self.restore_threshold:
            status = FlowStatus.RESTORE
        else:
            status = FlowStatus.HALT

        return OfficeResult(
            office=office,
            function=function,
            status=status,
            score=score,
            notes=notes,
        )


def run_kingdom_information_flow(packet: Dict[str, Any]) -> Dict[str, Any]:
    governor = KingdomInformationFlowGovernor()
    result = governor.evaluate(packet)

    return {
        "engine": "Engine 2",
        "module": "Kingdom Information Flow Governor",
        "status": result.status.value,
        "final_score": result.final_score,
        "ruling": result.ruling,
        "information_flow": (
            "I* / Seed -> King / Kingdom -> Sovereign-Priest / Tree SOP -> "
            "Clairvoyant -> Servant-Sage -> Marketplace -> Feedback -> Clairvoyant only"
        ),
        "boundary_law": "Feedback informs perception only. Feedback never rewrites I*.",
        "sequence": [
            {
                "office": item.office,
                "function": item.function,
                "status": item.status.value,
                "score": item.score,
                "notes": item.notes,
            }
            for item in result.sequence
        ],
    }


if __name__ == "__main__":
    test_packet = {
        "i_star_constant": 1.0,
        "identity_lock": 0.96,
        "attempted_identity_rewrite": 0.0,

        "boundary_integrity": 0.91,
        "jurisdiction_clear": 0.90,
        "kingdom_containment": 0.88,

        "sop_alignment": 0.93,
        "doctrinal_integrity": 0.92,
        "consecration_clarity": 0.89,

        "trajectory_clarity": 0.84,
        "prediction_stability": 0.81,
        "feedback_integrated_to_clairvoyant": 0.86,
        "signal_noise": 0.04,

        "expression_clarity": 0.86,
        "output_alignment": 0.88,
        "identity_filter_strength": 0.91,
        "unnecessary_motion": 0.03,

        "marketplace_contact": 0.84,
        "consequence_visibility": 0.83,
        "feedback_route_to_clairvoyant_only": 1.0,
        "marketplace_identity_pressure": 0.0,
    }

    print(run_kingdom_information_flow(test_packet))

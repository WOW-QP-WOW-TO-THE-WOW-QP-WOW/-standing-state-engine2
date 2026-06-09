# sabbath_restoration_engine.py
# Standing State 243-node lattice
# Engine 2 upgrade:
# Sabbath Restoration Engine
#
# Embodies:
# - Identity Strain Accumulation
# - K_auto subtractive restoration
# - Rule-19 under NSRL-12
# - Sabbath State as lawful restoration before collapse
# - Standing State persistence through flux
#
# Thesis:
# The Standing State remains stationary through flux
# because restoration is admitted before collapse.

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List


class SabbathStatus(Enum):
    STANDING = "STANDING"
    SABBATH = "SABBATH"
    RESTORE = "RESTORE"
    HALT = "HALT"


@dataclass(frozen=True)
class NSRL12Rule19:
    """
    Rule-19 under NSRL-12.
    Sabbath is not passivity.
    Sabbath is lawful restoration when hidden strain approaches the admissible boundary.
    """
    rule_id: str = "NSRL-12/RULE-19"
    name: str = "SABBATH_STATE"
    identity_law: str = "A becomes A, because A knows it is A."
    principle: str = "Restoration is admitted before collapse."


@dataclass
class IdentityStrainState:
    """
    Tracks hidden deformation before visible collapse.
    The system may still report STANDING while strain accumulates beneath the surface.
    """
    strain: float = 0.0
    fatigue: float = 0.0
    hidden_deformation: float = 0.0

    def accumulate(
        self,
        volatility_exposure: float,
        compression_score: float,
        phase_lock: float,
        non_coupling: float,
    ) -> float:
        compression_gap = max(0.0, 1.0 - compression_score)
        phase_gap = max(0.0, 1.0 - phase_lock)
        coupling_gap = max(0.0, 1.0 - non_coupling)

        added_strain = (
            volatility_exposure * 0.35
            + compression_gap * 0.30
            + phase_gap * 0.20
            + coupling_gap * 0.15
        )

        self.strain = min(1.0, self.strain + added_strain)
        self.fatigue = min(1.0, self.fatigue + added_strain * 0.60)
        self.hidden_deformation = min(1.0, self.hidden_deformation + added_strain * 0.40)

        return self.strain

    def restore(self, k_auto: float) -> None:
        """
        K_auto performs subtractive restoration.
        It reduces strain, fatigue, and hidden deformation.
        """
        restoration_power = max(0.0, min(1.0, k_auto))

        self.strain = max(0.0, self.strain - restoration_power * 0.45)
        self.fatigue = max(0.0, self.fatigue - restoration_power * 0.30)
        self.hidden_deformation = max(0.0, self.hidden_deformation - restoration_power * 0.25)


@dataclass
class SabbathRestorationEngine:
    """
    Sabbath Restoration Engine.

    If visible compression is strong but hidden strain is rising,
    the system enters Sabbath before collapse.

    Sabbath reduces execution pressure and increases K_auto restoration.
    """
    rule19: NSRL12Rule19 = field(default_factory=NSRL12Rule19)
    strain_state: IdentityStrainState = field(default_factory=IdentityStrainState)

    sabbath_threshold: float = 0.55
    restore_threshold: float = 0.35
    halt_threshold: float = 0.85

    base_k_auto: float = 0.30
    sabbath_k_auto: float = 0.75

    def evaluate(
        self,
        step: int,
        compression_score: float,
        phase_lock: float,
        non_coupling: float,
        volatility_exposure: float,
        identity_invariant: bool = True,
    ) -> Dict[str, object]:

        if not identity_invariant:
            return self._report(
                step=step,
                status=SabbathStatus.HALT,
                compression_score=compression_score,
                phase_lock=phase_lock,
                non_coupling=non_coupling,
                volatility_exposure=volatility_exposure,
                k_auto=0.0,
                reason="HALT: identity invariant breached.",
            )

        strain = self.strain_state.accumulate(
            volatility_exposure=volatility_exposure,
            compression_score=compression_score,
            phase_lock=phase_lock,
            non_coupling=non_coupling,
        )

        if strain >= self.halt_threshold:
            status = SabbathStatus.HALT
            k_auto = 0.0
            reason = "HALT: hidden deformation exceeded admissible boundary."

        elif strain >= self.sabbath_threshold:
            status = SabbathStatus.SABBATH
            k_auto = self.sabbath_k_auto
            reason = "SABBATH_STATE: Rule-19 admitted restoration before collapse."
            self.strain_state.restore(k_auto)

        elif strain >= self.restore_threshold:
            status = SabbathStatus.RESTORE
            k_auto = self.base_k_auto
            reason = "RESTORE: identity strain rising; K_auto restoration applied."
            self.strain_state.restore(k_auto)

        else:
            status = SabbathStatus.STANDING
            k_auto = self.base_k_auto
            reason = "STANDING: identity invariant holds and strain remains admissible."
            self.strain_state.restore(k_auto * 0.50)

        return self._report(
            step=step,
            status=status,
            compression_score=compression_score,
            phase_lock=phase_lock,
            non_coupling=non_coupling,
            volatility_exposure=volatility_exposure,
            k_auto=k_auto,
            reason=reason,
        )

    def _report(
        self,
        step: int,
        status: SabbathStatus,
        compression_score: float,
        phase_lock: float,
        non_coupling: float,
        volatility_exposure: float,
        k_auto: float,
        reason: str,
    ) -> Dict[str, object]:

        return {
            "engine": "Sabbath Restoration Engine",
            "rule": self.rule19.rule_id,
            "state": self.rule19.name,
            "step": step,
            "identity_law": self.rule19.identity_law,
            "principle": self.rule19.principle,
            "compression_score": round(compression_score, 3),
            "phase_lock": round(phase_lock, 3),
            "non_coupling": round(non_coupling, 3),
            "volatility_exposure": round(volatility_exposure, 3),
            "identity_strain": round(self.strain_state.strain, 3),
            "fatigue": round(self.strain_state.fatigue, 3),
            "hidden_deformation": round(self.strain_state.hidden_deformation, 3),
            "k_auto": round(k_auto, 3),
            "status": status.value,
            "reason": reason,
            "declaration": self._declaration(status),
        }

    def _declaration(self, status: SabbathStatus) -> str:
        if status == SabbathStatus.STANDING:
            return "The Standing State remains."
        if status == SabbathStatus.RESTORE:
            return "Restore phase-lock. Preserve the coordinate."
        if status == SabbathStatus.SABBATH:
            return "Be still. Restoration is lawful. Identity remains invariant."
        return "HALT. Identity preservation requires full stop."


if __name__ == "__main__":
    engine = SabbathRestorationEngine()

    sequence = [
        {
            "step": 1,
            "compression_score": 0.982,
            "phase_lock": 0.940,
            "non_coupling": 1.000,
            "volatility_exposure": 0.200,
        },
        {
            "step": 2,
            "compression_score": 0.910,
            "phase_lock": 0.880,
            "non_coupling": 0.970,
            "volatility_exposure": 0.350,
        },
        {
            "step": 3,
            "compression_score": 0.934,
            "phase_lock": 0.920,
            "non_coupling": 0.980,
            "volatility_exposure": 0.300,
        },
        {
            "step": 4,
            "compression_score": 0.960,
            "phase_lock": 0.950,
            "non_coupling": 0.990,
            "volatility_exposure": 0.250,
        },
        {
            "step": 5,
            "compression_score": 0.820,
            "phase_lock": 0.760,
            "non_coupling": 0.900,
            "volatility_exposure": 0.650,
        },
        {
            "step": 6,
            "compression_score": 0.780,
            "phase_lock": 0.720,
            "non_coupling": 0.870,
            "volatility_exposure": 0.700,
        },
    ]

    print("=== SABBATH RESTORATION ENGINE ===")

    for item in sequence:
        report = engine.evaluate(**item)
        print(f"\n--- STEP {item['step']} ---")
        for key, value in report.items():
            print(f"{key:34}: {value}")

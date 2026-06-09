# budget_reallocation_243.py
# Standing State 243 — Budget Reallocation Engine
#
# Purpose:
# Route finite energy between the 11 organism systems.
#
# Specialization Law:
# This module does NOT heal.
# This module does NOT fight threats.
# This module does NOT digest.
# This module does NOT select routes.
# This module only reallocates budget between specialized systems.
#
# Rule:
# Energy may move.
# Jurisdiction may not.
# I* remains invariant.

from dataclasses import dataclass
from enum import Enum


class OrganState(Enum):
    STABLE = "STABLE"
    REST_REQUIRED = "REST_REQUIRED"
    REPAIR_REQUIRED = "REPAIR_REQUIRED"
    SUPPRESSED = "SUPPRESSED"
    CRITICAL = "CRITICAL"


@dataclass
class OrganSignal:
    organ: str
    risk: float
    fatigue: float
    suppression: float
    repair: float
    state: str


@dataclass
class ReallocationDecision:
    organ: str
    base_budget: float
    adjusted_budget: float
    delta: float
    action: str
    reason: str


ORGANS = [
    "NERVOUS",
    "ENDOCRINE",
    "IMMUNE",
    "CIRCULATORY",
    "LYMPHATIC",
    "MUSCULOSKELETAL",
    "RESPIRATORY",
    "DIGESTIVE",
    "INTEGUMENTARY",
    "EXCRETORY",
    "REGENERATIVE",
]


BASE_BUDGET = {
    "NERVOUS": 9.0,
    "ENDOCRINE": 8.0,
    "IMMUNE": 9.0,
    "CIRCULATORY": 10.0,
    "LYMPHATIC": 8.0,
    "MUSCULOSKELETAL": 9.0,
    "RESPIRATORY": 9.0,
    "DIGESTIVE": 9.0,
    "INTEGUMENTARY": 7.0,
    "EXCRETORY": 7.0,
    "REGENERATIVE": 15.0,
}


def classify_signal(signal):
    if signal.risk >= 0.85:
        return OrganState.CRITICAL.value

    if signal.repair >= 0.35:
        return OrganState.REPAIR_REQUIRED.value

    if signal.fatigue >= 0.30:
        return OrganState.REST_REQUIRED.value

    if signal.suppression >= 0.30:
        return OrganState.SUPPRESSED.value

    return OrganState.STABLE.value


def reallocate(signals, execution_mode="BASELINE"):
    adjusted = dict(BASE_BUDGET)
    decisions = []

    critical_organs = []
    rest_organs = []
    repair_organs = []
    suppressed_organs = []

    for signal in signals:
        state = classify_signal(signal)
        signal.state = state

        if state == "CRITICAL":
            critical_organs.append(signal.organ)
        elif state == "REST_REQUIRED":
            rest_organs.append(signal.organ)
        elif state == "REPAIR_REQUIRED":
            repair_organs.append(signal.organ)
        elif state == "SUPPRESSED":
            suppressed_organs.append(signal.organ)

    # 1. Critical organs receive immediate support.
    for organ in critical_organs:
        adjusted[organ] += 6.0

    # 2. Rest-required organs receive recovery support.
    for organ in rest_organs:
        adjusted[organ] += 3.0

    # 3. Repair-required organs receive repair budget.
    for organ in repair_organs:
        adjusted[organ] += 4.0

    # 4. Suppressed organs receive reactivation window unless emergency mode dominates.
    for organ in suppressed_organs:
        if execution_mode in ["EXTERNAL_SURVIVAL_STATE", "HALT_STATE"]:
            adjusted[organ] -= 2.0
        else:
            adjusted[organ] += 2.5

    # 5. Emergency survival pulls from nonessential budgets.
    if execution_mode == "EXTERNAL_SURVIVAL_STATE":
        for organ in ["DIGESTIVE", "REGENERATIVE", "REPRODUCTIVE"]:
            if organ in adjusted:
                adjusted[organ] -= 4.0

        for organ in ["NERVOUS", "CIRCULATORY", "RESPIRATORY", "MUSCULOSKELETAL"]:
            adjusted[organ] += 4.0

    # 6. Internal repair favors immune / lymph / regenerative / excretory.
    if execution_mode == "INTERNAL_REPAIR_STATE":
        for organ in ["IMMUNE", "LYMPHATIC", "REGENERATIVE", "EXCRETORY", "CIRCULATORY"]:
            adjusted[organ] += 4.0

        for organ in ["MUSCULOSKELETAL", "DIGESTIVE"]:
            adjusted[organ] -= 2.0

    # 7. Recovery favors rebuilding and intake.
    if execution_mode == "RECOVERY_STATE":
        for organ in ["DIGESTIVE", "REGENERATIVE", "RESPIRATORY", "LYMPHATIC"]:
            adjusted[organ] += 4.0

        for organ in ["MUSCULOSKELETAL"]:
            adjusted[organ] -= 2.0

    # 8. Halt conserves all nonessential execution.
    if execution_mode == "HALT_STATE":
        for organ in ORGANS:
            adjusted[organ] *= 0.75

        for organ in ["NERVOUS", "CIRCULATORY", "RESPIRATORY"]:
            adjusted[organ] += 5.0

    # Normalize to 100 total.
    adjusted = normalize(adjusted)

    for organ in ORGANS:
        base = BASE_BUDGET[organ]
        new = adjusted[organ]
        delta = round(new - base, 4)

        if delta > 1.0:
            action = "INCREASE_BUDGET"
            reason = "Organ requires increased support under present state."
        elif delta < -1.0:
            action = "REDUCE_BUDGET"
            reason = "Organ temporarily down-regulated to preserve lawful arrival."
        else:
            action = "MAINTAIN_BUDGET"
            reason = "Organ remains within normal allocation range."

        decisions.append(
            ReallocationDecision(
                organ=organ,
                base_budget=round(base, 4),
                adjusted_budget=round(new, 4),
                delta=delta,
                action=action,
                reason=reason,
            )
        )

    return decisions


def normalize(budget):
    cleaned = {}

    for organ, value in budget.items():
        cleaned[organ] = max(1.0, float(value))

    total = sum(cleaned.values())

    if total <= 0:
        return BASE_BUDGET

    return {
        organ: round((value / total) * 100.0, 4)
        for organ, value in cleaned.items()
    }


def demo_signals():
    return [
        OrganSignal("NERVOUS", 0.89, 0.35, 0.0, 0.0, ""),
        OrganSignal("ENDOCRINE", 0.02, 0.05, 0.0, 0.0, ""),
        OrganSignal("IMMUNE", 0.02, 0.05, 0.0, 0.0, ""),
        OrganSignal("CIRCULATORY", 0.89, 0.35, 0.0, 0.0, ""),
        OrganSignal("LYMPHATIC", 0.72, 0.0, 0.24, 0.12, ""),
        OrganSignal("MUSCULOSKELETAL", 0.81, 0.27, 0.0, 0.0, ""),
        OrganSignal("RESPIRATORY", 0.81, 0.27, 0.0, 0.0, ""),
        OrganSignal("DIGESTIVE", 0.86, 0.0, 0.38, 0.20, ""),
        OrganSignal("INTEGUMENTARY", 0.02, 0.05, 0.0, 0.0, ""),
        OrganSignal("EXCRETORY", 0.72, 0.0, 0.24, 0.12, ""),
        OrganSignal("REGENERATIVE", 0.86, 0.0, 0.38, 0.20, ""),
    ]


def print_report(decisions, mode):
    print("\n================================")
    print("BUDGET REALLOCATION 243")
    print("================================")
    print("execution mode:", mode)

    print("\n--- REALLOCATION REPORT ---")
    for d in decisions:
        print("\norgan:", d.organ)
        print("base budget:", d.base_budget)
        print("adjusted budget:", d.adjusted_budget)
        print("delta:", d.delta)
        print("action:", d.action)
        print("reason:", d.reason)

    total = sum(d.adjusted_budget for d in decisions)
    print("\n--- TOTAL ---")
    print("total adjusted budget:", round(total, 4))

    print("\nSPECIALIZATION LAW:")
    print("Budget reallocates only.")
    print("Organs keep their own functions.")
    print("Immune remains immune.")
    print("Circulatory remains circulatory.")
    print("Digestive remains digestive.")
    print("Nervous remains nervous.")
    print("Energy may move. Jurisdiction may not.")
    print("I* remains invariant.")


def main():
    print("\n================================")
    print("STANDING STATE BUDGET REALLOCATION")
    print("================================")
    print("1. Demo: baseline pressure")
    print("2. Demo: internal repair")
    print("3. Demo: external survival")
    print("4. Demo: recovery")
    print("5. Demo: halt")
    print("6. Exit")

    while True:
        choice = input("\nSelect > ").strip()

        if choice == "1":
            mode = "BASELINE_STATE"
            decisions = reallocate(demo_signals(), mode)
            print_report(decisions, mode)

        elif choice == "2":
            mode = "INTERNAL_REPAIR_STATE"
            decisions = reallocate(demo_signals(), mode)
            print_report(decisions, mode)

        elif choice == "3":
            mode = "EXTERNAL_SURVIVAL_STATE"
            decisions = reallocate(demo_signals(), mode)
            print_report(decisions, mode)

        elif choice == "4":
            mode = "RECOVERY_STATE"
            decisions = reallocate(demo_signals(), mode)
            print_report(decisions, mode)

        elif choice == "5":
            mode = "HALT_STATE"
            decisions = reallocate(demo_signals(), mode)
            print_report(decisions, mode)

        elif choice == "6":
            print("Budget reallocation closed.")
            break

        else:
            print("Invalid selection.")


if __name__ == "__main__":
    main()
